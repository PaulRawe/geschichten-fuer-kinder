#!/usr/bin/env python3
"""Pin-Autopilot für Pinterest (lernolotl.de).

Liest pins/plan.json und schreibt pro Pinnwand eine RSS-Datei pins/feed-<feed>.xml.
In jeder Datei stehen alle Pins, deren "datum" heute oder früher ist.
Pinterest liest diese Dateien regelmäßig und macht aus neuen Einträgen automatisch Pins.

Wird täglich von der GitHub Action "Pin-Autopilot" gestartet.
Von Hand testen: python3 scripts/pin_feed.py [--datum 2026-12-20]
"""
import argparse
import datetime as dt
import html
import json
import os
import sys
import urllib.error
import urllib.request
from email.utils import format_datetime
from zoneinfo import ZoneInfo

HIER = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HIER)
PLAN = os.path.join(REPO, "pins", "plan.json")
ZIEL = os.path.join(REPO, "pins")
TZ = ZoneInfo("Europe/Berlin")

MAX_TITEL = 100
MAX_TEXT = 500


def kuerzen(text, grenze):
    text = " ".join(text.split())
    if len(text) <= grenze:
        return text
    schnitt = text[: grenze - 1].rsplit(" ", 1)[0]
    return schnitt.rstrip(" ,;:–-") + "…"


def beschreibung(pin):
    text = pin.get("beschreibung", "").strip()
    tags = pin.get("hashtags", "").strip()
    if tags and len(text) + 2 + len(tags) <= MAX_TEXT:
        return text + "\n\n" + tags
    return kuerzen(text, MAX_TEXT)


_ONLINE = {}


def ist_online(link):
    """23.12.2026: Pins mit "nur_wenn_online" warten, bis ihre Zielseite da ist (Server-Update).
    Nur ein klares „gibt es nicht“ (404/410) hält den Pin zurück – ist der Server nur kurz nicht erreichbar, läuft alles weiter."""
    if link not in _ONLINE:
        try:
            anfrage = urllib.request.Request(link, headers={"User-Agent": "Lernolotl-Pin-Autopilot"})
            with urllib.request.urlopen(anfrage, timeout=20):
                _ONLINE[link] = True
        except urllib.error.HTTPError as fehler:
            _ONLINE[link] = fehler.code not in (404, 410)
        except (OSError, ValueError):
            _ONLINE[link] = True
        if not _ONLINE[link]:
            print(f"Zielseite noch nicht online, Pins warten: {link}")
    return _ONLINE[link]


_TEXT = {}


def steht_da(link, text):
    """24.12.2026: Pins mit "nur_wenn_text" warten, bis dieser Text auf der Zielseite steht (z. B. Versuch im Admin freigegeben).
    Ist die Seite nicht lesbar, wartet der Pin bis zum nächsten Tag."""
    if link not in _TEXT:
        try:
            anfrage = urllib.request.Request(link.split("#")[0], headers={"User-Agent": "Lernolotl-Pin-Autopilot"})
            with urllib.request.urlopen(anfrage, timeout=20) as antwort:
                _TEXT[link] = antwort.read().decode("utf-8", "replace")
        except (OSError, ValueError):
            _TEXT[link] = ""
    if text not in _TEXT[link]:
        print(f"Text noch nicht auf der Seite, Pin wartet: {link}")
        return False
    return True


def feed_xml(seite, feed, pinnwand, eintraege):
    x = html.escape
    teile = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<rss version="2.0" xmlns:media="http://search.yahoo.com/mrss/" xmlns:atom="http://www.w3.org/2005/Atom">',
        "<channel>",
        f"<title>{x('Lernolotl – ' + pinnwand)}</title>",
        f"<link>{x(seite)}/</link>",
        f"<description>{x('Pins von Lernolotl für die Pinnwand ' + pinnwand)}</description>",
        "<language>de-de</language>",
        f'<atom:link href="{x(seite)}/pins/feed-{x(feed)}.xml" rel="self" type="application/rss+xml"/>',
    ]
    # Neueste zuerst (übliche RSS-Reihenfolge); Pinterest veröffentlicht die ältesten zuerst.
    for pin in sorted(eintraege, key=lambda p: (p["datum"], p["id"]), reverse=True):
        bild = f"{seite}/{pin['bild']}"
        groesse = os.path.getsize(os.path.join(REPO, pin["bild"]))
        tag = dt.datetime.fromisoformat(pin["datum"]).replace(hour=7, tzinfo=TZ)
        teile += [
            "<item>",
            f"<title>{x(kuerzen(pin['titel'], MAX_TITEL))}</title>",
            f"<link>{x(pin['link'])}</link>",
            f"<description>{x(beschreibung(pin))}</description>",
            f'<guid isPermaLink="false">lernolotl-pin-{x(pin["id"])}</guid>',
            f"<pubDate>{format_datetime(tag)}</pubDate>",
            f'<enclosure url="{x(bild)}" length="{groesse}" type="image/jpeg"/>',
            f'<media:content url="{x(bild)}" medium="image" type="image/jpeg"/>',
            "</item>",
        ]
    teile += ["</channel>", "</rss>", ""]
    return "\n".join(teile)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datum", help="so tun, als wäre heute dieses Datum (JJJJ-MM-TT)")
    args = ap.parse_args()
    heute = dt.date.fromisoformat(args.datum) if args.datum else dt.datetime.now(TZ).date()

    plan = json.load(open(PLAN, encoding="utf-8"))
    seite = plan["seite"].rstrip("/")
    pins = plan["pins"]

    def faellig(p):
        return (dt.date.fromisoformat(p["datum"]) <= heute and (not p.get("nur_wenn_online") or ist_online(p["link"]))
                and (not p.get("nur_wenn_text") or steht_da(p["link"], p["nur_wenn_text"])))

    feeds = {}
    for pin in pins:
        feeds.setdefault(pin["feed"], {"pinnwand": pin["pinnwand"], "eintraege": []})
        if faellig(pin):
            feeds[pin["feed"]]["eintraege"].append(pin)

    geaendert = 0
    for feed, daten in sorted(feeds.items()):
        pfad = os.path.join(ZIEL, f"feed-{feed}.xml")
        neu = feed_xml(seite, feed, daten["pinnwand"], daten["eintraege"])
        alt = open(pfad, encoding="utf-8").read() if os.path.exists(pfad) else None
        if neu != alt:
            open(pfad, "w", encoding="utf-8").write(neu)
            geaendert += 1

    frei = sum(1 for p in pins if faellig(p))
    print(f"{heute}: {frei} von {len(pins)} Pins freigegeben, {len(feeds)} Feeds, {geaendert} geändert.")


if __name__ == "__main__":
    sys.exit(main())
