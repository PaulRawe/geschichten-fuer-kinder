#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Geschichten-Pins fuer den Pin-Autopilot (IDs GE..)
==================================================

Liest pins/geschichten_pins.json, baut daraus Pin-Bilder (1000 x 1500, JPEG)
nach pins/bilder/<ID>.jpg und traegt die Pins in pins/plan.json ein
(gleiche ID = wird ersetzt, alle anderen Pins bleiben unveraendert).
Der Pin-Autopilot (scripts/pin_feed.py) gibt jeden Morgen die Pins frei,
deren Datum erreicht ist - hier: ein Geschichten-Pin pro Tag.

Alle Geschichten-Pins kommen auf die schon vorhandene Pinnwand
"Bilderbuecher ueber Gefuehle und Familienalltag" (Feed
pins/feed-bilderbuecher-gefuehle-familienalltag.xml) - bei Pinterest ist
dafuer nichts neu einzurichten.

Aussehen wie die Buch-Pins (scripts/buch_pins.py): gruener Kopf, Bild aus
der Geschichte, Karte "Danach fragen", Fusszeile mit dem Lernolotl.

Aufruf im Repository-Wurzelverzeichnis:
    python3 scripts/geschichten_pins.py            # alle bauen
    python3 scripts/geschichten_pins.py GE03 GE10  # nur diese
"""

import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buch_pins as bp  # noqa: E402

DATEN = "pins/geschichten_pins.json"
PLAN = "pins/plan.json"
ZIEL = "pins/bilder"
FEED = "bilderbuecher-gefuehle-familienalltag"
FUSS = {
    "spruch": ["Vorlesen,", "reden, verstehen."],
    "zeile": "Kostenlose Geschichten für 3–10 Jahre",
    "adresse": "lernolotl.de",
    "figur": "lernolotl-reading.png",
}


# Schrift: Nunito aus /fonts (woff2) - Pillow liest woff2 direkt.
def _schrift(gewicht, groesse):
    schluessel = ("ge", gewicht, groesse)
    if schluessel not in bp._CACHE:
        pfad = f"fonts/nunito-latin-{gewicht}-normal.woff2"
        try:
            bp._CACHE[schluessel] = ImageFont.truetype(pfad, groesse)
        except OSError:
            bp._CACHE[schluessel] = ImageFont.truetype(bp._schriftdatei(gewicht), groesse)
    return bp._CACHE[schluessel]


bp.schrift = _schrift


def figur_laden(pfad, max_b, max_h):
    """Freigestellte Figur (PNG mit Transparenz) ohne Rahmen."""
    im = Image.open(pfad).convert("RGBA")
    faktor = min(max_b / im.width, max_h / im.height)
    return im.resize((max(1, round(im.width * faktor)), max(1, round(im.height * faktor))), Image.LANCZOS)


def hat_transparenz(pfad):
    im = Image.open(pfad)
    if im.mode not in ("RGBA", "LA", "P"):
        return False
    return im.convert("RGBA").getchannel("A").getextrema()[0] < 200


def frage_karte(leinwand, frage, oben, unten):
    d = ImageDraw.Draw(leinwand)
    karte = (56, oben, bp.W - 56, unten)
    bp.schatten(leinwand, karte, radius=26, staerke=40)
    bp.runde_box(d, karte, 26, bp.WEISS, bp.GRUEN, 3)
    d.text((karte[0] + 40, karte[1] + 30), "Danach gemeinsam reden:", font=_schrift(800, 30),
           fill=bp.GRUEN, anchor="lt")
    f, zeilen = bp.passend(d, "„" + frage + "“", 800, 40, 28, karte[2] - karte[0] - 80, 3)
    y = karte[1] + 84
    for z in zeilen[:3]:
        d.text((karte[0] + 40, y), z, font=f, fill=bp.TEXT, anchor="lt")
        y += int(f.size * 1.28)


def mitte(leinwand, pin, oben):
    karte_oben = 1150 - 40 - 250
    platz_o, platz_u = oben + 50, karte_oben - 40
    platz_h = platz_u - platz_o
    bilder = pin["bilder"]
    freigestellt = [b for b in bilder if hat_transparenz(b)]
    if len(bilder) == 2:
        # Lernolotl + eine Figur aus der Geschichte
        a = figur_laden(bilder[0], 400, platz_h) if bilder[0] in freigestellt else bp.bild_laden(bilder[0], 400, platz_h)
        if bilder[1] in freigestellt:
            b = figur_laden(bilder[1], 380, platz_h)
            gesamt = a.width + 40 + b.width
            x = (bp.W - gesamt) / 2
            leinwand.alpha_composite(a, (int(x), int(platz_o + (platz_h - a.height) / 2)))
            leinwand.alpha_composite(b, (int(x + a.width + 40), int(platz_o + (platz_h - b.height) / 2)))
        else:
            b = bp.bild_laden(bilder[1], 360, platz_h - 60)
            gesamt = a.width + 60 + b.width + 20
            x = (bp.W - gesamt) / 2
            leinwand.alpha_composite(a, (int(x), int(platz_o + (platz_h - a.height) / 2)))
            bp.bild_setzen(leinwand, b, x + a.width + 60, platz_o + (platz_h - b.height) / 2, drehung=-3)
    elif bilder and bilder[0] in freigestellt:
        a = figur_laden(bilder[0], 520, platz_h)
        leinwand.alpha_composite(a, (int((bp.W - a.width) / 2), int(platz_o + (platz_h - a.height) / 2)))
    else:
        im = bp.bild_laden(bilder[0], 820, platz_h)
        bp.bild_setzen(leinwand, im, (bp.W - im.width - 20) / 2, platz_o + (platz_h - im.height) / 2)
    bp.abzeichen(leinwand, pin["abzeichen"], bp.W - 50, oben + 24)
    frage_karte(leinwand, pin["frage"], karte_oben, 1150 - 40)


def pin_bauen(pin, repo):
    pin = dict(pin, fuer="zum Vorlesen")
    leinwand = Image.new("RGBA", (bp.W, bp.H), bp.MITTE + (255,))
    d = ImageDraw.Draw(leinwand)
    probe = Image.new("RGBA", (bp.W, bp.H))
    kopf_unten = max(300, bp.kopf(probe, pin))
    d.rectangle((0, 0, bp.W, kopf_unten), fill=bp.GRUEN)
    bp.kopf(leinwand, pin)
    mitte(leinwand, pin, kopf_unten)
    bp.fusszeile(leinwand, FUSS, repo)
    return leinwand.convert("RGB")


def main():
    repo = os.getcwd()
    daten = json.load(open(DATEN, encoding="utf-8"))
    auswahl = set(sys.argv[1:])
    plan = json.load(open(PLAN, encoding="utf-8"))
    pinnwand = next(p["pinnwand"] for p in plan["pins"] if p["feed"] == FEED)

    neue = []
    for pin in daten["pins"]:
        if auswahl and pin["id"] not in auswahl:
            continue
        bild = pin_bauen(pin, repo)
        pfad = os.path.join(ZIEL, pin["id"] + ".jpg")
        bild.save(pfad, "JPEG", quality=86, progressive=True)
        assert len(pin["titel"]) <= 100, pin["id"] + ": Titel zu lang"
        neue.append({
            "id": pin["id"], "gruppe": "geschichten", "pinnwand": pinnwand, "feed": FEED,
            "titel": pin["titel"], "beschreibung": pin["beschreibung"], "hashtags": pin["hashtags"],
            "link": pin["link"], "bild": pfad.replace(os.sep, "/"), "datum": pin["datum"],
        })
        print("gebaut:", pfad)

    nach_id = {e["id"]: e for e in neue}
    plan["pins"] = [nach_id.pop(p["id"], p) for p in plan["pins"]] + list(nach_id.values())
    with open(PLAN, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neue)} Geschichten-Pins im Plan, insgesamt {len(plan['pins'])} Pins.")


if __name__ == "__main__":
    main()
