#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lobkärtchen-Pins für den Pin-Autopilot (IDs LK..), 26.12.2026
============================================================
Werben für die kostenlosen Kärtchen auf creator.lernolotl.de/lobkarten/ (Übersicht + 13 Seiten).
Zwei Arten:  karten = drei echte Karten groß  ·  blatt = das ganze A4-Blatt
Zeitplan nach Anlass (Zeugnis, Einschulung, Erkältungszeit, Schulstart …); Januar bis März wenige, weil dort schon viele andere Pins laufen.
Jeder Pin hat "nur_wenn_online": true – er wartet, bis Paul die Seiten hochgeladen hat.
Bilder: pins/quellen/lobkarten/ (aus den fertigen PDFs geschnitten).  Aufruf: python3 scripts/lobkarten_pins.py
"""
import json
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buch_pins as bp  # noqa: E402
import creator_pins  # noqa: E402,F401  (stellt die Schriften aus fonts/ ein)

B = "https://creator.lernolotl.de/lobkarten/"
Q = "pins/quellen/lobkarten/"
HAUSE, MOTI, KLASSE = "lernen-zu-hause-tipps-fuer-grundschuleltern", "hausaufgaben-und-motivation-grundschule", "klassenfuehrung-und-organisation-grundschule"
ADHS, LESEN = "adhs-und-autismus-lernen-zu-hause", "lesen-und-rechtschreibung-ueben-grundschule"
E, L, BEIDE = "für Eltern", "für Lehrkräfte", "für Eltern und Schule"
FUSS = {"lob": {"spruch": ["Drucken, schneiden,", "verschenken."], "zeile": "16 Kärtchen auf einem A4-Blatt", "adresse": "creator.lernolotl.de/lobkarten", "figur": "lernolotl-happy.png"},
        "namen": {"spruch": ["Mit Namen", "für jedes Kind."], "zeile": "Die Namen bleiben im Browser", "adresse": "creator.lernolotl.de/lobkarten", "figur": "lernolotl-waving.png"}}
ENDE = " Kostenlos als PDF, ohne Anmeldung. 16 Karten auf einem A4-Blatt, zum Ausschneiden und Laminieren."
NAMEN = " Wer mag, trägt vor dem Drucken die Namen der Kinder ein."

# (Datum, Art, Fuß, für wen, Pinnwand, Set, Karten, Überschrift, Unterzeile, Etikett, Pin-Titel, Beschreibung, Hashtags)
PINS = [
 ("2027-01-08", "karten", "lob", E, HAUSE, "brotdose", (0, 1, 4), "Kleine Post für die Brotdose", "16 Brotdosen-Nachrichten zum Ausdrucken", "gratis",
  "Brotdosen-Nachrichten für Kinder zum Ausdrucken – kostenlos", "Ein Satz, ein Bild, ein kleines Lächeln in der Pause." + ENDE, "#Brotdose #Grundschule #Schulkind #LobFürKinder #Lernolotl"),
 ("2027-01-15", "karten", "lob", L, KLASSE, "grundschule", (2, 0, 3), "Lob, das genau sagt, was gut war", "16 Lobkärtchen für die Grundschule", "gratis",
  "Lobkärtchen Grundschule kostenlos ausdrucken – 16 Lobkarten", "„Du hast jemandem geholfen“ sagt mehr als „Super gemacht“." + NAMEN + ENDE, "#Grundschule #Lobkarten #Lehrerleben #Klassenzimmer #Lernolotl"),
 ("2027-01-23", "karten", "namen", BEIDE, KLASSE, "zeugnis", (3, 1, 11), "Ein Kärtchen zum Zeugnis", "Was in keiner Note steht", "Halbjahr",
  "Kärtchen zum Zeugnis: 16 Mutmacher für jedes Kind", "„Noten sind Zahlen. Du bist viel mehr.“ Ein kleiner Gruß, der ins Zeugnis passt." + NAMEN + ENDE, "#Zeugnis #Halbjahreszeugnis #Grundschule #Mutmacher #Lernolotl"),
 ("2027-01-29", "karten", "lob", E, MOTI, "zeugnis", (8, 10, 7), "Zeugnistag? Sag zuerst das.", "Karten, die Mut machen statt Druck", "Halbjahr",
  "Zeugnistag in der Grundschule: Sätze, die Mut machen", "Vor der Note kommt das Kind. Diese Kärtchen sagen, was zählt." + ENDE, "#Zeugnis #Elterntipps #Grundschule #Motivation #Lernolotl"),
 ("2027-02-06", "karten", "lob", BEIDE, HAUSE, "trost-und-gute-besserung", (0, 3, 11), "Krank im Bett? Ein Gruß tut gut", "16 Trost- und Gute-Besserung-Karten", "gratis",
  "Gute-Besserung-Karten für Kinder zum Ausdrucken – kostenlos", "Für kranke Kinder, traurige Tage und als Gruß aus der Klasse." + ENDE, "#GuteBesserung #Trost #Grundschule #Kinder #Lernolotl"),
 ("2027-02-16", "karten", "lob", L, KLASSE, "warme-dusche", (0, 4, 14), "Warme Dusche: 16 Komplimente", "Für den Klassenrat oder den Wochenabschluss", "gratis",
  "Warme Dusche Grundschule: Komplimente-Karten kostenlos", "Die Kinder ziehen eine Karte oder suchen selbst aus, welches Kompliment passt." + ENDE, "#WarmeDusche #Klassenrat #Grundschule #SozialesLernen #Lernolotl"),
 ("2027-02-25", "karten", "lob", E, MOTI, "klassenarbeit", (0, 1, 13), "Kribbeln vor der Klassenarbeit?", "16 kleine Mutmacher fürs Mäppchen", "gratis",
  "Mutmacher vor der Klassenarbeit – 16 Karten zum Ausdrucken", "Eine Karte ins Mäppchen, einmal tief atmen, losschreiben." + ENDE, "#Klassenarbeit #Mutmacher #Grundschule #Elterntipps #Lernolotl"),
 ("2027-03-06", "karten", "lob", BEIDE, ADHS, "adhs-autismus", (0, 6, 10), "Klares Lob, ohne Umwege", "Ruhige Karten mit wörtlichen Sätzen", "reizarm",
  "Lobkarten für Kinder mit ADHS und Autismus – kostenlos", "Kurze Sätze, die genau sagen, was gelungen ist. Eine ruhige Farbe, ein Bild je Karte." + ENDE, "#ADHS #Autismus #Lob #Grundschule #Lernolotl"),
 ("2027-03-17", "karten", "lob", E, LESEN, "lesen", (0, 2, 11), "Lesen üben braucht Applaus", "16 Lobkarten fürs Lesen", "gratis",
  "Lobkarten fürs Lesen: Lesemotivation in der Grundschule", "Ein schweres Wort geknackt? Eine ganze Geschichte geschafft? Dafür gibt es eine Karte." + ENDE, "#LesenÜben #Lesemotivation #Grundschule #Klasse1 #Lernolotl"),
 ("2027-03-30", "karten", "lob", E, HAUSE, "mutmachkarten", (4, 0, 10), "Kleine Sätze, die Mut machen", "16 Mutmachkarten für Kinder", "gratis",
  "Mutmachkarten für Kinder: 16 Affirmationen zum Ausdrucken", "„Ich darf um Hilfe bitten. Das ist stark.“ Zum Aufhängen, Mitnehmen oder Morgens-Ziehen." + ENDE, "#Mutmachkarten #Affirmationen #Kinder #Grundschule #Lernolotl"),
 ("2027-04-07", "blatt", "lob", BEIDE, HAUSE, "uebersicht", (), "192 Lobkärtchen für Kinder", "Für Brotdose, Schule, Zeugnis und mehr", "gratis",
  "Lobkärtchen für Kinder kostenlos ausdrucken – 12 Anlässe", "Von der Brotdose bis zum Zeugnis: zu jedem Anlass ein Blatt mit 16 Karten." + NAMEN + " Kostenlos als PDF, ohne Anmeldung.", "#Lobkarten #Kinder #Grundschule #Freebie #Lernolotl"),
 ("2027-04-14", "karten", "namen", L, KLASSE, "geburtstag", (0, 6, 14), "Geburtstag in der Klasse?", "Kärtchen mit dem Namen des Kindes", "gratis",
  "Geburtstagskarten für die Klasse mit Namen – kostenlos", "Einmal drucken, das ganze Schuljahr verschenken." + NAMEN + ENDE, "#Geburtstag #Klassenzimmer #Grundschule #Lehrerleben #Lernolotl"),
 ("2027-04-22", "karten", "lob", BEIDE, LESEN, "lesen", (3, 6, 9), "Für kleine Bücherwürmer", "Lobkarten zum Welttag des Buches", "gratis",
  "Welttag des Buches Grundschule: Lobkarten fürs Lesen", "Zum Welttag des Buches am 23. April: kleine Karten als Lesezeichen-Gruß oder Dankeschön fürs Vorlesen." + ENDE, "#WelttagDesBuches #Lesen #Grundschule #Bücherwurm #Lernolotl"),
 ("2027-05-04", "karten", "lob", E, HAUSE, "brotdose", (8, 5, 7), "Was steckt heute in der Dose?", "Brot, Apfel und ein lieber Satz", "gratis",
  "Zettel für die Brotdose: 16 liebe Sätze zum Ausdrucken", "Außen an die Dose oder in den Ranzen: ein lieber Satz für die große Pause." + ENDE, "#Brotdose #Pausenbrot #Schulkind #Elterntipps #Lernolotl"),
 ("2027-05-11", "blatt", "namen", L, KLASSE, "selbst-gestalten", (), "Eigener Satz, eigener Name", "Leere Kärtchen zum Selbstbeschriften", "Vorlage",
  "Kärtchen selbst gestalten: Vorlage mit Bild, Text und Namen", "16 Lernolotl-Bilder mit Platz für deinen Satz. Von Hand beschriften oder am Bildschirm ausfüllen und drucken. Kostenlos und ohne Anmeldung.", "#Vorlage #Grundschule #Klassenzimmer #Freebie #Lernolotl"),
 ("2027-05-20", "karten", "lob", L, KLASSE, "warme-dusche", (5, 1, 13), "Komplimente machen ist lernbar", "Warme Dusche mit Bildkarten", "gratis",
  "Komplimente-Karten Grundschule: Ideen für die warme Dusche", "Für Kinder, denen gerade nichts einfällt: Karte aussuchen, vorlesen, verschenken." + ENDE, "#Komplimente #WarmeDusche #Klassenklima #Grundschule #Lernolotl"),
 ("2027-06-01", "karten", "lob", E, MOTI, "hausaufgaben", (0, 7, 15), "Hausaufgaben mit mehr Lob", "16 Motivationskarten für den Schreibtisch", "gratis",
  "Motivationskarten für Hausaufgaben kostenlos ausdrucken", "Vom Anfangen bis zum Aufräumen: Für jeden kleinen Schritt gibt es eine Karte." + ENDE, "#Hausaufgaben #Motivation #Grundschule #Elterntipps #Lernolotl"),
 ("2027-06-12", "karten", "namen", E, HAUSE, "einschulung", (3, 0, 10), "Ein Gruß für die Schultüte", "16 Kärtchen zur Einschulung", "Schulstart",
  "Karten zur Einschulung: Mutmacher für die Schultüte, gratis", "„Der Ranzen ist gepackt. Du bist bereit!“ Klein genug für die Schultüte." + NAMEN + ENDE, "#Einschulung #Schultüte #Schulanfang #Schulkind #Lernolotl"),
 ("2027-06-24", "karten", "namen", L, KLASSE, "zeugnis", (12, 5, 13), "Letzter Schultag: ein Gruß für jedes Kind", "Kärtchen zum Zeugnis und zum Abschied", "Schuljahresende",
  "Abschied Klasse 4 und Schuljahresende: Kärtchen mit Namen", "Klassenliste einfügen, drucken, zum Zeugnis legen. Die Namen bleiben im Browser." + ENDE, "#Schuljahresende #Zeugnis #Klasse4 #Lehrerleben #Lernolotl"),
 ("2027-07-10", "karten", "namen", L, KLASSE, "einschulung", (5, 0, 6), "Willkommen in Klasse 1", "Ein Kärtchen auf jedem Platz", "Schulstart",
  "Willkommenskarten Klasse 1 mit Namen – kostenlos drucken", "Klassenliste einfügen, einen Satz für alle wählen, drucken. So liegt am ersten Schultag auf jedem Platz ein Gruß. Kostenlos und ohne Anmeldung.", "#Einschulung #Klasse1 #ErsterSchultag #Lehrerleben #Lernolotl"),
 ("2027-07-31", "karten", "lob", E, HAUSE, "einschulung", (14, 13, 7), "Der erste Schultag kommt", "Kleine Karten gegen großes Kribbeln", "Schulstart",
  "Erster Schultag: 16 Mutmacher-Karten zum Ausdrucken", "Für den Ranzen, die Schultüte oder den Frühstückstisch." + ENDE, "#ErsterSchultag #Einschulung #Schulkind #Mutmacher #Lernolotl"),
 ("2027-08-20", "karten", "namen", L, KLASSE, "grundschule", (4, 1, 15), "Einmal drucken, 25 Namen drauf", "Lobkärtchen mit der ganzen Klassenliste", "mit Namen",
  "Lobkarten mit Namen für die ganze Klasse drucken – gratis", "Klassenliste einfügen, Lob auswählen, drucken. Die Namen bleiben im Browser und werden nicht gespeichert. Kostenlos und ohne Anmeldung.", "#Klassenzimmer #Lobkarten #Schulanfang #Lehrerleben #Lernolotl"),
 ("2027-09-07", "karten", "lob", E, MOTI, "hausaufgaben", (10, 3, 12), "Dranbleiben leicht gemacht", "Kleines Lob für jeden Schritt", "gratis",
  "Kind motivieren bei den Hausaufgaben: 16 Karten gratis", "„Du hast deinen Fehler selbst entdeckt. Stark!“ Lob für das Tun, nicht nur fürs Ergebnis." + ENDE, "#Hausaufgaben #Motivation #Grundschule #LernenZuHause #Lernolotl"),
 ("2027-09-21", "karten", "lob", E, MOTI, "klassenarbeit", (3, 6, 11), "Ich drücke dir die Daumen!", "Mutmacher für den Tag der Arbeit in Klasse 1–4", "gratis",
  "Aufgeregt vor der Klassenarbeit? 16 Mutmacher für Kinder", "Kleine Tipps und liebe Sätze für das Mäppchen." + ENDE, "#Klassenarbeit #Grundschule #Mutmacher #Elterntipps #Lernolotl"),
 ("2027-10-08", "karten", "lob", E, ADHS, "adhs-autismus", (2, 5, 14), "Pause gemacht? Das ist ein Lob wert", "Klare Lobkarten für Kinder mit ADHS und Autismus", "reizarm",
  "Lob für Kinder mit ADHS und Autismus: klare Bildkarten", "Wörtliche Sätze für das, was im Alltag viel Kraft kostet: warten, Pause machen, um Hilfe bitten." + ENDE, "#ADHS #Autismus #Alltag #Grundschule #Lernolotl"),
 ("2027-10-20", "karten", "lob", L, KLASSE, "trost-und-gute-besserung", (6, 2, 12), "Ein Kind fehlt? Schickt einen Gruß", "Gute-Besserung-Karten aus der Klasse", "gratis",
  "Gute Besserung von der Klasse: Karten zum Ausdrucken", "„Deine Klasse denkt an dich!“ Eine Karte in die Mappe mit den Aufgaben, und der Gruß kommt an." + ENDE, "#GuteBesserung #Klasse #Grundschule #Lehrerleben #Lernolotl"),
]


def mitte_karten(leinwand, pin, oben):
    """drei Karten aufgefächert, die mittlere vorn"""
    chips = 1150 - 56 - 58
    platz = chips - 30 - (oben + 30)
    my = oben + 30 + platz / 2 + 6
    for i, (name, hoch, cx, dy, w) in enumerate(((pin["karten"][0], .80, 212, 16, 8), (pin["karten"][2], .80, 788, 16, -8), (pin["karten"][1], .93, 500, 0, 0))):
        im = Image.open(Q + name + ".webp").convert("RGBA")
        h = int(platz * hoch)
        im = im.resize((round(im.width * h / im.height), h), Image.LANCZOS).rotate(w, resample=Image.BICUBIC, expand=True)
        x, y = int(cx - im.width / 2), int(my + dy - im.height / 2)
        r = 26 if w else 8
        bp.schatten(leinwand, (x + r, y + r, x + im.width - r, y + im.height - r), radius=40)
        leinwand.alpha_composite(im, (x, y))
    bp.abzeichen(leinwand, pin["abzeichen"], bp.W - 40, oben - 28)
    bp.chip_reihe(leinwand, pin["chips"], chips)


def bauen(pin):
    if pin["art"] == "blatt":
        return bp.pin_bauen(dict(pin, art="cover"), FUSS, os.getcwd())
    alt, bp.mitte_cover = bp.mitte_cover, mitte_karten
    try:
        return bp.pin_bauen(dict(pin, art="cover"), FUSS, os.getcwd())
    finally:
        bp.mitte_cover = alt


def main():
    plan = json.load(open("pins/plan.json", encoding="utf-8"))
    namen = {p["feed"]: p["pinnwand"] for p in plan["pins"]}
    neu = []
    for n, (datum, art, fuss, fuer, feed, satz, karten, kopf, unter, abz, titel, text, tags) in enumerate(PINS, 1):
        nr = f"LK{n:02d}"
        assert len(titel) <= 100 and len(text) + 2 + len(tags) <= 500, (nr, len(titel), len(text))
        p = dict(art=art, fuss=fuss, fuer=fuer, marke="Lobkärtchen", kopf=kopf, unter=unter, abzeichen=abz, chips=["kostenlos", "PDF", "ohne Anmeldung"],
                 karten=[f"{satz}-{i}" for i in karten], bild=f"{Q}{satz}-blatt.webp")
        bild = f"pins/bilder/{nr}.jpg"
        bauen(p).save(bild, "JPEG", quality=86, progressive=True)
        neu.append({"id": nr, "gruppe": "lobkarten", "pinnwand": namen[feed], "feed": feed, "titel": titel, "beschreibung": text, "hashtags": tags,
                    "link": B if satz == "uebersicht" else f"{B}{satz}/", "bild": bild, "datum": datum, "nur_wenn_online": True})
    ids = {p["id"] for p in neu}
    plan["pins"] = [p for p in plan["pins"] if p["id"] not in ids] + neu
    with open("pins/plan.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neu)} Pins; insgesamt {len(plan['pins'])}.")


if __name__ == "__main__":
    main()
