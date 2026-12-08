#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Buch-Pins fuer den Pin-Autopilot
================================

Liest pins/buch_pins.json, baut daraus Pin-Bilder (1000 x 1500, JPEG) nach
pins/bilder/<ID>.jpg und traegt die Pins in pins/plan.json ein. Vorhandene
Eintraege mit derselben ID werden ersetzt, alle anderen Pins bleiben
unveraendert. Der Pin-Autopilot (scripts/pin_feed.py) gibt sie dann am
eingetragenen Datum frei.

Aussehen wie die uebrigen Lernolotl-Pins: gruener Kopf, heller Mittelteil,
Fusszeile mit dem Lernolotl und der Internetadresse.

Schrift: Nunito (OFL). Ordner mit den Schriftdateien per Umgebungsvariable
LERNOLOTL_SCHRIFTEN angeben (Dateien nunito-latin-<700|800|900>-normal.woff
oder .ttf). Ohne Nunito wird DejaVu Sans genommen.

Aufruf im Repository-Wurzelverzeichnis:
    python3 scripts/buch_pins.py            # alle Buch-Pins bauen
    python3 scripts/buch_pins.py BU02 BU15  # nur diese
"""

import glob
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H = 1000, 1500
GRUEN = (47, 124, 88)
GRUEN_DUNKEL = (31, 77, 56)
MITTE = (236, 241, 237)
FUSS = (228, 244, 234)
HELL = (228, 244, 234)
TEXT = (31, 58, 46)
GELB = (255, 214, 92)
WEISS = (255, 255, 255)

DATEN = "pins/buch_pins.json"
PLAN = "pins/plan.json"
ZIEL = "pins/bilder"


# ---------------------------------------------------------------- Schrift
def _schriftdatei(gewicht):
    ordner = os.environ.get("LERNOLOTL_SCHRIFTEN", "")
    for endung in ("ttf", "woff"):
        for muster in (f"nunito-latin-{gewicht}-normal.{endung}", f"Nunito-*{gewicht}*.{endung}"):
            treffer = glob.glob(os.path.join(ordner, muster)) if ordner else []
            if treffer:
                return treffer[0]
    return "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


_CACHE = {}


def schrift(gewicht, groesse):
    schluessel = (gewicht, groesse)
    if schluessel not in _CACHE:
        _CACHE[schluessel] = ImageFont.truetype(_schriftdatei(gewicht), groesse)
    return _CACHE[schluessel]


def breite(d, text, f):
    return d.textlength(text, font=f)


def umbrechen(d, text, f, max_breite):
    zeilen, zeile = [], ""
    for wort in text.split():
        probe = (zeile + " " + wort).strip()
        if breite(d, probe, f) <= max_breite or not zeile:
            zeile = probe
        else:
            zeilen.append(zeile)
            zeile = wort
    if zeile:
        zeilen.append(zeile)
    return zeilen


def passend(d, text, gewicht, start, minimum, max_breite, max_zeilen):
    """Groesste Schrift, bei der der Text in max_zeilen passt.
    Passt er nicht in eine Zeile, wird bevorzugt am Gedankenstrich bzw. Doppelpunkt umbrochen."""
    for groesse in range(start, minimum - 1, -2):
        f = schrift(gewicht, groesse)
        zeilen = umbrechen(d, text, f, max_breite)
        if len(zeilen) > 1 and max_zeilen >= 2:
            for trenner, rest in ((" – ", " –"), (": ", ":")):
                if trenner in text:
                    a, b = text.split(trenner, 1)
                    if breite(d, a + rest, f) <= max_breite and breite(d, b, f) <= max_breite:
                        zeilen = [a + rest, b]
                        break
        if len(zeilen) <= max_zeilen and all(breite(d, z, f) <= max_breite for z in zeilen):
            return f, zeilen
    f = schrift(gewicht, minimum)
    return f, umbrechen(d, text, f, max_breite)


# ---------------------------------------------------------------- Bausteine
def runde_box(d, box, radius, fuellung, rand=None, randbreite=0):
    d.rounded_rectangle(box, radius=radius, fill=fuellung, outline=rand, width=randbreite)


def schatten(leinwand, box, radius=18, versatz=(0, 14), unschaerfe=22, staerke=70):
    x0, y0, x1, y1 = box
    rand = unschaerfe * 3
    ebene = Image.new("RGBA", (int(x1 - x0) + 2 * rand, int(y1 - y0) + 2 * rand), (0, 0, 0, 0))
    ImageDraw.Draw(ebene).rounded_rectangle(
        (rand, rand, rand + (x1 - x0), rand + (y1 - y0)), radius=radius, fill=(20, 50, 35, staerke))
    ebene = ebene.filter(ImageFilter.GaussianBlur(unschaerfe))
    leinwand.alpha_composite(ebene, (int(x0 - rand + versatz[0]), int(y0 - rand + versatz[1])))


def haken(d, x, y, groesse, farbe):
    d.line([(x, y + groesse * 0.55), (x + groesse * 0.38, y + groesse * 0.9), (x + groesse, y + groesse * 0.12)],
           fill=farbe, width=max(3, int(groesse * 0.2)), joint="curve")


def chip_reihe(leinwand, chips, y):
    d = ImageDraw.Draw(leinwand)
    f = schrift(800, 28)
    pad_x, hoehe, abstand, haken_g = 22, 58, 16, 20
    breiten = [pad_x * 2 + haken_g + 12 + breite(d, c, f) for c in chips]
    gesamt = sum(breiten) + abstand * (len(chips) - 1)
    while gesamt > W - 80 and f.size > 20:
        f = schrift(800, f.size - 2)
        breiten = [pad_x * 2 + haken_g + 12 + breite(d, c, f) for c in chips]
        gesamt = sum(breiten) + abstand * (len(chips) - 1)
    x = (W - gesamt) / 2
    for c, b in zip(chips, breiten):
        runde_box(d, (x, y, x + b, y + hoehe), 14, WEISS, GRUEN, 3)
        haken(d, x + pad_x, y + (hoehe - haken_g) / 2, haken_g, GRUEN)
        d.text((x + pad_x + haken_g + 12, y + hoehe / 2), c, font=f, fill=GRUEN_DUNKEL, anchor="lm")
        x += b + abstand
    return y + hoehe


def abzeichen(leinwand, text, rechts, oben):
    d = ImageDraw.Draw(leinwand)
    f = schrift(900, 30)
    b = breite(d, text, f) + 44
    box = (rechts - b, oben, rechts, oben + 56)
    runde_box(d, box, 28, GELB)
    d.text(((box[0] + box[2]) / 2, oben + 28), text, font=f, fill=TEXT, anchor="mm")


def bild_laden(pfad, max_b, max_h):
    im = Image.open(pfad)
    im = ImageOps.exif_transpose(im).convert("RGB")
    faktor = min(max_b / im.width, max_h / im.height)
    return im.resize((max(1, round(im.width * faktor)), max(1, round(im.height * faktor))), Image.LANCZOS)


def bild_setzen(leinwand, im, x, y, rand=10, drehung=0.0, radius=10):
    """Bild mit weissem Rand und Schatten, optional leicht gedreht."""
    rahmen = Image.new("RGBA", (im.width + 2 * rand, im.height + 2 * rand), (0, 0, 0, 0))
    ImageDraw.Draw(rahmen).rounded_rectangle((0, 0, rahmen.width - 1, rahmen.height - 1), radius=radius, fill=WEISS)
    rahmen.paste(im, (rand, rand))
    if drehung:
        rahmen = rahmen.rotate(drehung, resample=Image.BICUBIC, expand=True)
    schatten(leinwand, (x + 6, y + 6, x + rahmen.width - 6, y + rahmen.height - 6), radius=radius)
    leinwand.alpha_composite(rahmen, (int(x), int(y)))
    return rahmen.width, rahmen.height


# ---------------------------------------------------------------- Teile
def kopf(leinwand, pin):
    d = ImageDraw.Draw(leinwand)
    # Zeile "für Eltern · [Marke]"
    f_klein = schrift(700, 30)
    fuer = pin.get("fuer", "für Eltern") + " ·"   # Feld "fuer" in buch_pins.json, z. B. "für Lehrkräfte"
    d.text((56, 52), fuer, font=f_klein, fill=HELL, anchor="lm")
    x = 56 + breite(d, fuer, f_klein) + 14
    f_marke = schrift(800, 26)
    mb = breite(d, pin["marke"], f_marke) + 32
    runde_box(d, (x, 32, x + mb, 72), 20, WEISS)
    d.text((x + mb / 2, 52), pin["marke"], font=f_marke, fill=GRUEN, anchor="mm")

    f_titel, zeilen = passend(d, pin["kopf"], 900, 72, 50, W - 112, 2)
    y = 100
    for z in zeilen:
        d.text((56, y), z, font=f_titel, fill=WEISS, anchor="lt")
        y += int(f_titel.size * 1.12)
    f_unter, uzeilen = passend(d, pin["unter"], 700, 34, 26, W - 112, 2)
    y += 10
    for z in uzeilen:
        d.text((56, y), z, font=f_unter, fill=HELL, anchor="lt")
        y += int(f_unter.size * 1.25)
    return y + 34


def fusszeile(leinwand, fuss, repo):
    d = ImageDraw.Draw(leinwand)
    oben = 1150
    d.rectangle((0, oben, W, H), fill=FUSS)
    figur = Image.open(os.path.join(repo, fuss["figur"])).convert("RGBA")
    figur.thumbnail((290, 270), Image.LANCZOS)
    leinwand.alpha_composite(figur, (int(160 - figur.width / 2), int(oben + 40 + (270 - figur.height) / 2)))
    x = 330
    f_spruch = schrift(900, 50)
    y = oben + 58
    for z in fuss["spruch"]:
        d.text((x, y), z, font=f_spruch, fill=GRUEN, anchor="lt")
        y += 60
    f_zeile = schrift(700, 28)
    d.text((x, y + 14), fuss["zeile"], font=f_zeile, fill=TEXT, anchor="lt")
    f_adr = schrift(800, 30)
    ab = breite(d, fuss["adresse"], f_adr) + 48
    py = y + 72
    runde_box(d, (x, py, x + ab, py + 62), 14, GRUEN)
    d.text((x + ab / 2, py + 31), fuss["adresse"], font=f_adr, fill=WEISS, anchor="mm")


def mitte_cover(leinwand, pin, oben):
    unten_chips = 1150 - 56 - 58
    platz_h = unten_chips - 50 - (oben + 50)
    im = bild_laden(pin["bild"], 640, platz_h)
    x = (W - im.width - 20) / 2
    y = oben + 46 + (platz_h - im.height) / 2
    bb, bh = bild_setzen(leinwand, im, x, y)
    abzeichen(leinwand, pin["abzeichen"], x + bb + 30, y - 24)
    chip_reihe(leinwand, pin["chips"], unten_chips)


def mitte_einblick(leinwand, pin, oben):
    unten_chips = 1150 - 56 - 58
    platz_h = unten_chips - 40 - (oben + 40)
    a = bild_laden(pin["seiten"][0], 470, platz_h - 120)
    b = bild_laden(pin["seiten"][1], 470, platz_h - 120)
    mitte_y = oben + 40 + platz_h / 2
    # linke Seite etwas hoeher, rechte etwas tiefer - wie aufgefaechert
    bild_setzen(leinwand, a, 40, mitte_y - a.height / 2 - 70, drehung=3)
    bild_setzen(leinwand, b, W - b.width - 70, mitte_y - b.height / 2 + 50, drehung=-3)
    abzeichen(leinwand, pin["abzeichen"], W - 50, oben + 30)
    chip_reihe(leinwand, pin["chips"], unten_chips)


def mitte_themen(leinwand, pin, oben):
    d = ImageDraw.Draw(leinwand)
    unten_chips = 1150 - 56 - 58
    karte = (48, oben + 44, W - 48, unten_chips - 40)
    schatten(leinwand, karte, radius=28, staerke=45)
    runde_box(d, karte, 28, WEISS)
    abzeichen(leinwand, pin["abzeichen"], karte[2] - 30, karte[1] - 26)
    f_vor = schrift(800, 30)
    d.text((karte[0] + 48, karte[1] + 52), pin.get("vorspann", "Diese Themen kommen dran:"), font=f_vor, fill=GRUEN, anchor="lt")
    f_thema = schrift(900, 40)
    y = karte[1] + 120
    zeilen_h = (karte[3] - 150 - y) / len(pin["themen"])
    for i, thema in enumerate(pin["themen"], 1):
        cy = y + zeilen_h / 2
        d.ellipse((karte[0] + 48, cy - 30, karte[0] + 108, cy + 30), fill=GRUEN)
        d.text((karte[0] + 78, cy), str(i), font=schrift(900, 32), fill=WEISS, anchor="mm")
        f = f_thema
        while breite(d, thema, f) > 470 and f.size > 28:
            f = schrift(900, f.size - 2)
        d.text((karte[0] + 132, cy), thema, font=f, fill=TEXT, anchor="lm")
        y += zeilen_h
    # kleines Cover rechts
    im = bild_laden(pin["bild"], 230, 330)
    bild_setzen(leinwand, im, karte[2] - im.width - 70, karte[1] + 140, rand=8, drehung=-4)
    # Trennlinie und Hinweis
    ly = karte[3] - 96
    for xx in range(karte[0] + 40, karte[2] - 40, 16):
        d.line((xx, ly, xx + 8, ly), fill=(190, 214, 200), width=2)
    pfeil_y = karte[3] - 50
    ax = karte[0] + 48
    d.line((ax, pfeil_y, ax + 26, pfeil_y), fill=GRUEN, width=5)
    d.polygon([(ax + 22, pfeil_y - 10), (ax + 36, pfeil_y), (ax + 22, pfeil_y + 10)], fill=GRUEN)
    d.text((ax + 50, pfeil_y), pin.get("hinweis", "Zu jedem Thema: Elternseite + Übungsblätter"),
           font=schrift(800, 29), fill=GRUEN, anchor="lm")
    chip_reihe(leinwand, pin["chips"], unten_chips)


def pin_bauen(pin, fuesse, repo):
    leinwand = Image.new("RGBA", (W, H), MITTE + (255,))
    d = ImageDraw.Draw(leinwand)
    # Kopfhoehe vorab messen, dann gruen hinterlegen
    probe = Image.new("RGBA", (W, H))
    kopf_unten = max(300, kopf(probe, pin))
    d.rectangle((0, 0, W, kopf_unten), fill=GRUEN)
    kopf(leinwand, pin)
    {"cover": mitte_cover, "einblick": mitte_einblick, "themen": mitte_themen}[pin["art"]](leinwand, pin, kopf_unten)
    fusszeile(leinwand, fuesse[pin["fuss"]], repo)
    return leinwand.convert("RGB")


# ---------------------------------------------------------------- Plan
PLAN_FELDER = ("id", "gruppe", "pinnwand", "feed", "titel", "beschreibung", "hashtags", "link", "bild", "datum")


def main():
    repo = os.getcwd()
    daten = json.load(open(DATEN, encoding="utf-8"))
    auswahl = set(sys.argv[1:])
    plan = json.load(open(PLAN, encoding="utf-8"))
    # Pinnwand-Namen der vorhandenen Feeds uebernehmen, damit die Feed-Titel gleich bleiben
    namen = {}
    for p in plan["pins"]:
        if not p["id"].startswith("BU"):
            namen.setdefault(p["feed"], p["pinnwand"])

    neue = []
    for pin in daten["pins"]:
        if auswahl and pin["id"] not in auswahl:
            continue
        pin = dict(pin)
        pin["pinnwand"] = namen.get(pin["feed"], pin["pinnwand"])
        bild = pin_bauen(pin, daten["fusszeilen"], repo)
        pfad = os.path.join(ZIEL, pin["id"] + ".jpg")
        bild.save(pfad, "JPEG", quality=86, optimize=True, progressive=True)
        eintrag = {k: pin.get(k) for k in PLAN_FELDER}
        eintrag["gruppe"] = pin.get("gruppe", "buecher")   # Saison-Pins: "saison"
        eintrag["bild"] = pfad.replace(os.sep, "/")
        assert len(eintrag["titel"]) <= 100, pin["id"] + ": Titel zu lang"
        neue.append(eintrag)
        print("gebaut:", pfad)

    # vorhandene Eintraege an ihrer Stelle ersetzen, neue hinten anhaengen
    nach_id = {e["id"]: e for e in neue}
    plan["pins"] = [nach_id.pop(p["id"], p) for p in plan["pins"]] + list(nach_id.values())
    with open(PLAN, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neue)} Buch-Pins im Plan, insgesamt {len(plan['pins'])} Pins.")


if __name__ == "__main__":
    main()
