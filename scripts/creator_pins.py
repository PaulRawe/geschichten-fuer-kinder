#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Creator-Pins fuer den Pin-Autopilot (IDs CR...)
===============================================

Baut aus den Material-Seiten von creator.lernolotl.de Pinterest-Pins
(1000 x 1500, JPEG) – vor allem fuer Eltern: Themenseiten Mathe/Deutsch/
Englisch/Sachunterricht (Blatt + Loesung), Vorschule (je 2 Pins),
„Was lernt mein Kind?“, Elterninfos, Feste und Jahreszeiten (zur Saison),
Klassenmaskottchen und Zielgruppen-Seiten.

Quellen (nur zum Bauen noetig, nicht im Repository):
  MATERIAL = Ordner „material“ des Creator-Projekts (seiten.json, llms.txt,
             seiten/<url>/index.html, img/...)
  Umgebungsvariable LERNOLOTL_MATERIAL, Standard ../Aufgabengeneratoren/material

Ergebnis:
  pins/creator_pins.json  – Liste aller CR-Pins (Text, Link, Pinnwand, Datum)
  pins/bilder/CR###.jpg   – Bilder
  pins/plan.json          – CR-Eintraege werden ersetzt/angehaengt

Zeitplan: ein Pin pro Tag ab START, Saison-Pins an festen Tagen zusaetzlich.
Die Kategorien wechseln sich gleichmaessig ab.

Aufruf im Repository-Wurzelverzeichnis:
    LERNOLOTL_MATERIAL=/pfad/material python3 scripts/creator_pins.py
"""

import datetime as dt
import html
import json
import os
import re
import sys

from PIL import Image, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buch_pins as bp  # noqa: E402

MATERIAL = os.environ.get("LERNOLOTL_MATERIAL", "../Aufgabengeneratoren/material")
IMG = os.path.join(MATERIAL, "img")
BASIS = "https://creator.lernolotl.de"
START = dt.date(2026, 12, 24)
PLAN = "pins/plan.json"
ZIEL = "pins/bilder"
DATEN = "pins/creator_pins.json"

FEEDS = {
    "mathe": "mathe-ueben-zu-hause-grundschule",
    "deutsch": "lesen-und-rechtschreibung-ueben-grundschule",
    "englisch": "englisch-grundschule-ueben-zu-hause",
    "zuhause": "lernen-zu-hause-tipps-fuer-grundschuleltern",
    "adhs": "adhs-und-autismus-lernen-zu-hause",
    "elternarbeit": "elternarbeit-elterninfos-und-elternbriefe",
    "klasse": "klassenfuehrung-und-organisation-grundschule",
    "klassentiere": "klassentiere-und-klassenmaskottchen-arbeitsblaetter",
}

FUESSE = {
    "eltern": {"spruch": ["Üben zu Hause –", "kurz und ruhig."], "zeile": "Jedes Blatt mit Lösung · Klasse 1–4",
               "adresse": "creator.lernolotl.de", "figur": "lernolotl-happy.png"},
    "vorschule": {"spruch": ["Spielerisch", "schulbereit."], "zeile": "Kostenlose Vorschulblätter als PDF",
                  "adresse": "creator.lernolotl.de", "figur": "lernolotl-waving.png"},
    "lehrkraft": {"spruch": ["Jedes Blatt", "mit Lösung."], "zeile": "3 Stufen · reizarm · Klasse 1–4",
                  "adresse": "creator.lernolotl.de", "figur": "lernolotl-reading.png"},
}

# Eltern-Themen zuerst: Vorschule und Elternseiten sind nach ca. 60 % der Zeit durch
GEWICHT = {"vorschule": 0.6, "eltern": 0.6}

SAISON = {  # Seite -> Datum der Veroeffentlichung (etwa 3–6 Wochen vorher)
    "/arbeitsblaetter/feste-und-jahreszeiten/": "2027-02-01",
    "/arbeitsblaetter/feste-und-jahreszeiten/fruehling/": "2027-03-01",
    "/arbeitsblaetter/feste-und-jahreszeiten/muttertag/": "2027-04-19",
    "/arbeitsblaetter/feste-und-jahreszeiten/sommer/": "2027-06-01",
    "/arbeitsblaetter/feste-und-jahreszeiten/schulstart/": "2027-07-12",
    "/arbeitsblaetter/feste-und-jahreszeiten/herbst/": "2027-09-01",
    "/arbeitsblaetter/feste-und-jahreszeiten/halloween/": "2027-10-01",
    "/arbeitsblaetter/feste-und-jahreszeiten/sankt-martin/": "2027-10-15",
    "/arbeitsblaetter/feste-und-jahreszeiten/advent-und-weihnachten/": "2027-11-08",
}


# ---------------------------------------------------------------- Schrift
def _schrift(gewicht, groesse):
    schluessel = ("cr", gewicht, groesse)
    if schluessel not in bp._CACHE:
        try:
            bp._CACHE[schluessel] = ImageFont.truetype(f"fonts/nunito-latin-{gewicht}-normal.woff2", groesse)
        except OSError:
            bp._CACHE[schluessel] = ImageFont.truetype(bp._schriftdatei(gewicht), groesse)
    return bp._CACHE[schluessel]


bp.schrift = _schrift


# ---------------------------------------------------------------- Quellen lesen
def llms_eintraege():
    text = open(os.path.join(MATERIAL, "llms.txt"), encoding="utf-8").read()
    aus = {}
    for titel, url, beschr in re.findall(r"^- \[([^\]]+)\]\((https://creator\.lernolotl\.de[^)]+)\): (.+)$", text, re.M):
        aus.setdefault(url.replace(BASIS, ""), (titel.strip(), beschr.strip()))
    return aus


def seite_info(url):
    pfad = os.path.join(MATERIAL, "seiten", url.strip("/"), "index.html")
    if not os.path.exists(pfad):
        return {"h1": "", "imgs": []}
    s = open(pfad, encoding="utf-8").read()
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S)
    imgs = [i for i in re.findall(r'src="/material/img/([^"]+)"', s)
            if not i.startswith("figuren") and "hefte/" not in i]
    return {"h1": re.sub(r"<[^>]+>", "", html.unescape(h1.group(1))).strip() if h1 else "",
            "imgs": list(dict.fromkeys(imgs))}


def da(rel):
    return os.path.exists(os.path.join(IMG, rel))


def klasse_von(*texte):
    for t in texte:
        m = re.search(r"Klassen? (\d(?:\s*(?:–|-|und|bis)\s*\d)?)", t)
        if m:
            return "Klasse " + re.sub(r"\s*(?:-|und|bis)\s*", "–", m.group(1))
    return "Klasse 1–4"


def kurz(titel):
    t = re.split(r" – | \| ", titel)[0]
    return t.replace(" mit Lernolotl", "").strip()


# ---------------------------------------------------------------- Pins zusammenstellen
def pins_sammeln():
    llms = llms_eintraege()
    seiten = json.load(open(os.path.join(MATERIAL, "seiten.json"), encoding="utf-8"))["seiten"]
    plan = json.load(open(PLAN, encoding="utf-8"))
    alt_links = {p["link"].replace(BASIS, "") for p in plan["pins"] if not p["id"].startswith("CR")}
    toepfe = {k: [] for k in ("vorschule", "mathe", "deutsch", "englisch", "sachunterricht", "eltern", "rest")}
    saison = []

    for s in seiten:
        url = s["url"]
        if s.get("sport") or s.get("zeugnis") or s.get("klassenplaner") or url.startswith(
                ("/arbeitsblaetter/sport", "/blatt-code", "/zeugnis", "/klassenplaner", "/uebungshefte", "/fuer/daz")):
            continue
        titel, beschr = llms.get(url, (s.get("titel", ""), ""))
        info = seite_info(url)
        teile = url.strip("/").split("/")
        link = BASIS + url

        if s["typ"] == "thema":
            fach = teile[1] if len(teile) > 1 else ""
            slug = teile[-1]
            bild = next((c for c in (slug, "sachunterricht-" + slug) if da(c + ".webp")), None)
            if not bild or fach not in ("mathe", "deutsch", "englisch", "sachunterricht"):
                continue
            seiten_b = [bild + ".webp", bild + "_loesung.webp"] if da(bild + "_loesung.webp") else [bild + ".webp"]
            fachname = {"mathe": "Mathe", "deutsch": "Deutsch", "englisch": "Englisch", "sachunterricht": "Sachunterricht"}[fach]
            kl = klasse_von(titel, beschr)
            if fach == "sachunterricht":
                chips = ["mit Lösung", "Beispielblatt als PDF", "Einheit im Creator"]
                fuer, fuss = "für Grundschule", "lehrkraft"
                feed = FEEDS["zuhause"]
                tags = "#Sachunterricht #Grundschule #Arbeitsblatt #Unterrichtsmaterial #Lernolotl"
                unter = "Arbeitsblatt mit Lösung – Beispiel gratis"
            else:
                chips = ["mit Lösung", "3 Stufen", "ohne Anmeldung"]
                fuer, fuss = "für Eltern", "eltern"
                feed = FEEDS[fach]
                tags = {"mathe": "#MatheÜben #Grundschule #LernenZuHause #Arbeitsblatt #Lernolotl",
                        "deutsch": "#DeutschÜben #Rechtschreibung #Grundschule #LernenZuHause #Lernolotl",
                        "englisch": "#EnglischGrundschule #EnglischLernen #Vokabeln #LernenZuHause #Lernolotl"}[fach]
                unter = "Übungsblatt + Lösung – gratis als PDF"
            toepfe[fach].append(dict(
                art="einblick" if len(seiten_b) == 2 else "cover", seiten=seiten_b, bild=seiten_b[0],
                fuer=fuer, marke=f"{fachname} · {kl}", kopf=kurz(titel), unter=unter, abzeichen=kl, chips=chips,
                fuss=fuss, feed=feed, titel=titel, beschreibung=beschr + " Ohne Anmeldung als PDF.", hashtags=tags,
                link=link, gruppe="creator-" + fach))
            continue

        bilder = [b for b in info["imgs"] if da(b)]
        if url.startswith("/fuer/vorschule"):
            name = info["h1"] or kurz(titel)
            tags = "#Vorschule #Vorschulkinder #Kita #Schulstart #Lernolotl"
            if len(bilder) >= 2:
                toepfe["vorschule"].append(dict(
                    art="einblick", seiten=bilder[:2], bild=bilder[0], fuer="für Kita-Eltern", marke="Vorschule",
                    kopf=name, unter="Kostenlose Vorschulblätter als PDF", abzeichen="5–6 Jahre",
                    chips=["kostenlos", "als PDF", "mit Lösungen"], fuss="vorschule", feed=FEEDS["zuhause"],
                    titel=titel, beschreibung=beschr, hashtags=tags, link=link, gruppe="creator-vorschule"))
            dritte = bilder[2] if len(bilder) >= 3 else (bilder[0] if bilder else None)
            if dritte:
                toepfe["vorschule"].append(dict(
                    art="cover", seiten=[dritte], bild=dritte, fuer="für Kita-Eltern", marke="Vorschule",
                    kopf="Vorschule: " + name if not name.lower().startswith(("vorschule", "kostenlose")) else name,
                    unter="Spielerisch üben – fürs erste Schuljahr", abzeichen="kostenlos",
                    chips=["Feinmotorik", "Sprache", "Zahlen"] if url == "/fuer/vorschule/" else ["ohne Anmeldung", "zum Ausdrucken", "mit Lernolotl"],
                    fuss="vorschule", feed=FEEDS["zuhause"],
                    titel=(name + " – Vorschulblätter zum Ausdrucken")[:100],
                    beschreibung=beschr + " Ideal für das letzte Kita-Jahr: kurz, ruhig und mit dem Lernolotl.",
                    hashtags=tags, link=link, gruppe="creator-vorschule"))
            continue

        if not bilder:
            continue
        if url in alt_links:
            continue
        seiten_b = bilder[:2]
        eintrag = dict(art="einblick" if len(seiten_b) == 2 else "cover", seiten=seiten_b, bild=seiten_b[0],
                       kopf=info["h1"] or kurz(titel), titel=titel, beschreibung=beschr, link=link)

        if url.startswith("/fuer/eltern"):
            fach_feed = FEEDS["zuhause"]
            if "mathe" in url or "rechenschwaeche" in url:
                fach_feed = FEEDS["mathe"]
            elif "deutsch" in url or "lrs" in url:
                fach_feed = FEEDS["deutsch"]
            elif "englisch" in url:
                fach_feed = FEEDS["englisch"]
            elif "konzentration" in url:
                fach_feed = FEEDS["adhs"]
            eintrag.update(fuer="für Eltern", marke="Lernolotl für Eltern", unter="Tipps für zu Hause + Blätter mit Lösung",
                           abzeichen=klasse_von(titel), chips=["Tipps", "Blätter mit Lösung", "ohne Anmeldung"],
                           fuss="eltern", feed=fach_feed, gruppe="creator-eltern",
                           hashtags="#Grundschule #Elterntipps #LernenZuHause #Schulkind #Lernolotl")
            toepfe["eltern"].append(eintrag)
        elif url in SAISON:
            eintrag.update(fuer="für Grundschule", marke="Feste & Jahreszeiten", unter="Arbeitsblätter, Ideen und Wortspeicher",
                           abzeichen="Klasse 1–4", chips=["mit Lösung", "Klasse 1–4", "zur Jahreszeit"],
                           fuss="lehrkraft", feed=FEEDS["zuhause"], gruppe="creator-saison", datum=SAISON[url],
                           hashtags="#Grundschule #Jahreszeiten #Feste #Arbeitsblatt #Lernolotl")
            saison.append(eintrag)
        elif url.startswith("/elterninfo"):
            eintrag.update(fuer="für Kita & Schule", marke="Elterninfo", unter="Aushang + Handzettel zum Weitergeben",
                           abzeichen="zum Aushängen", chips=["mit QR-Code", "Text für den Elternbrief", "als PDF"],
                           fuss="eltern", feed=FEEDS["elternarbeit"], gruppe="creator-elterninfo",
                           hashtags="#Elternarbeit #Elternbrief #Kita #Grundschule #Lernolotl")
            toepfe["rest"].append(eintrag)
        elif url.startswith("/arbeitsblaetter/klassenmaskottchen/"):
            eintrag.update(fuer="für Lehrkräfte", marke="Klassenmaskottchen", unter="Euer Klassentier oben auf jedem Blatt",
                           abzeichen="Klasse 1–4", chips=["eigenes Kopfbild", "mit Lösung", "3 Stufen"],
                           fuss="lehrkraft", feed=FEEDS["klassentiere"], gruppe="creator-klassentiere",
                           hashtags="#Klassentier #Klassenmaskottchen #Grundschule #Arbeitsblatt #Lernolotl")
            toepfe["rest"].append(eintrag)
        else:
            adhs = any(k in url for k in ("foerderschule", "therapie", "reizarm", "nachteilsausgleich"))
            eintrag.update(fuer="für Fachkräfte" if adhs else "für Lehrkräfte", marke="Lernolotl Creator",
                           unter="Arbeitsblätter mit Lösung in Minuten", abzeichen=klasse_von(titel),
                           chips=["3 Stufen", "reizarm", "mit Lösung"], fuss="lehrkraft",
                           feed=FEEDS["adhs"] if adhs else FEEDS["klasse"], gruppe="creator-lehrkraefte",
                           hashtags="#Grundschule #Unterrichtsmaterial #Arbeitsblätter #Lehrerleben #Lernolotl")
            toepfe["rest"].append(eintrag)

    # gleichmaessig mischen: immer der Topf, der am weitesten zurueckliegt
    reihe, stand = [], {k: 0 for k in toepfe}
    gesamt = sum(len(v) for v in toepfe.values())
    for _ in range(gesamt):
        k = min((k for k in toepfe if stand[k] < len(toepfe[k])), key=lambda k: (stand[k] + 1) / len(toepfe[k]) * GEWICHT.get(k, 1.0))
        reihe.append(toepfe[k][stand[k]])
        stand[k] += 1
    for i, p in enumerate(reihe):
        p["datum"] = (START + dt.timedelta(days=i)).isoformat()
    alle = reihe + saison
    alle.sort(key=lambda p: p["datum"])
    for n, p in enumerate(alle, 1):
        p["id"] = f"CR{n:03d}"
        p["titel"] = p["titel"][:100]
    return alle


# ---------------------------------------------------------------- Bauen
def bauen(pin):
    p = dict(pin)
    p["seiten"] = [os.path.join(IMG, s) for s in pin["seiten"]]
    p["bild"] = os.path.join(IMG, pin["bild"])
    return bp.pin_bauen(p, FUESSE, os.getcwd())


def main():
    alle = pins_sammeln()
    plan = json.load(open(PLAN, encoding="utf-8"))
    namen = {}
    for p in plan["pins"]:
        namen.setdefault(p["feed"], p["pinnwand"])
    neue = []
    for pin in alle:
        pfad = os.path.join(ZIEL, pin["id"] + ".jpg")
        bauen(pin).save(pfad, "JPEG", quality=84, progressive=True)
        neue.append({"id": pin["id"], "gruppe": pin["gruppe"], "pinnwand": namen[pin["feed"]], "feed": pin["feed"],
                     "titel": pin["titel"], "beschreibung": pin["beschreibung"], "hashtags": pin["hashtags"],
                     "link": pin["link"], "bild": pfad.replace(os.sep, "/"), "datum": pin["datum"]})
    json.dump({"_info": "Creator-Pins (CR..), gebaut mit scripts/creator_pins.py aus den Material-Seiten.",
               "pins": alle}, open(DATEN, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    plan["pins"] = [p for p in plan["pins"] if not p["id"].startswith("CR")] + neue
    with open(PLAN, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neue)} Creator-Pins, {neue[0]['datum']} bis {max(p['datum'] for p in neue)}; insgesamt {len(plan['pins'])} Pins.")


if __name__ == "__main__":
    main()
