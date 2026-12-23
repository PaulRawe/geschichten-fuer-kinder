#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ausgewählte Pins für den Pin-Autopilot, 23.12.2026: Klasse statt Masse.
  SU01–SU16  Sachunterricht: 16 ausgesuchte Themen (von 136 ohne Pin) – Kinderfrage als Überschrift, zur passenden Jahreszeit
  TR01–TR09  Themenreihen: mehrere Sachthemen zu einer Unterrichtsreihe verbinden
  BU39–BU42  Bücher „mit klarer Struktur“ (Mathe 1, Lesen und Schreiben 1; bei Amazon seit 14.12.2026)
Fakten und Lernziele stammen von den Themenseiten (creator.lernolotl.de), Bilder liegen in pins/quellen/auswahl/.
Aufruf im Repository:  python3 scripts/auswahl_pins.py   (gleiche ID = wird ersetzt)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buch_pins as bp  # noqa: E402
import creator_pins  # noqa: E402,F401  (stellt die Schriften aus fonts/ ein)

B = "https://creator.lernolotl.de"
Q = "pins/quellen/auswahl/"
KLASSE = "klassenfuehrung-und-organisation-grundschule"
FUSS = {"lehrkraft": {"spruch": ["Ganze Einheiten,", "fertig geplant."], "zeile": "Sachunterricht Klasse 1–4 · mit Lösungen", "adresse": "creator.lernolotl.de", "figur": "lernolotl-reading.png"},
        "reihe": {"spruch": ["Themen verbinden,", "Zeit sparen."], "zeile": "30 fertige Reihen oder deine eigene", "adresse": "creator.lernolotl.de", "figur": "lernolotl-happy.png"},
        "klar": {"spruch": ["Ruhe, Struktur,", "kleine Schritte."], "zeile": "Übungsheft für zu Hause · bei Amazon", "adresse": "creator.lernolotl.de/uebungshefte", "figur": "lernolotl-waving.png"}}

# Thema: (Datum, Klassen, Thema, Überschrift = Kinderfrage, vier Lernziele, Pin-Titel, Beschreibung)
SU = {
 "steinzeit": ("2027-01-23", "3–4", "Steinzeit", "Wo kaufte man in der Steinzeit ein?", ["Werkzeuge aus Stein", "Jagen und Sammeln", "Feuer nutzen", "Alt- und Jungsteinzeit"],
   "Steinzeit Grundschule – Arbeitsblätter für Klasse 3 und 4", "Faustkeil, Feuer und die ersten Bauern: eine ganze Unterrichtseinheit zur Steinzeit mit Lösungen."),
 "sicher-im-internet": ("2027-01-30", "3–4", "Medien", "Wer schreibt da eigentlich im Chat?", ["Private Daten erkennen", "Passwörter geheim halten", "Regeln für Fotos und Chats", "Bei Unsicherheit: Hilfe holen"],
   "Sicher im Internet – Arbeitsblätter Grundschule Klasse 3 und 4", "Passend zum Safer Internet Day im Februar: Daten, Passwort, Fotos und Chat kindgerecht erklärt. Mit Lösungen."),
 "erste-hilfe": ("2027-02-12", "3–4", "Erste Hilfe", "Nasenbluten: Kopf vor oder zurück?", ["Ruhig bleiben, Hilfe holen", "Notruf 112 üben", "Nasenbluten: Kopf nach vorne", "Kleine Verbrennungen kühlen"],
   "Erste Hilfe Grundschule – Arbeitsblätter für Klasse 3 und 4", "Notruf, Nasenbluten, kleine Verbrennungen: So üben Kinder, was im Notfall hilft. Unterrichtseinheit mit Rollenspiel und Lösungen."),
 "kontinente": ("2027-02-20", "3–4", "Erde und Karten", "Welcher Kontinent ist fast ganz von Eis bedeckt?", ["Sieben Kontinente nennen", "Nach Größe ordnen", "Europa finden", "Kontinent oder Land?"],
   "Kontinente Grundschule – Arbeitsblätter für Klasse 3 und 4", "Namen, Größen und Ozeane: Die Kinder ordnen die Kontinente und finden Europa auf der Weltkarte. Unterrichtseinheit mit Lösungen."),
 "gesund-essen": ("2027-03-06", "1–4", "Ernährung", "Wie groß ist eine Portion Obst?", ["Gute Durstlöscher", "Portionen mit der Hand messen", "Abwechslung auf dem Teller", "Pausenfrühstück planen"],
   "Gesund essen Grundschule – Arbeitsblätter mit Lösung", "Wasser, Obst, Vollkorn und Abwechslung: Die Kinder messen Portionen mit der eigenen Hand und planen ihr Pausenfrühstück."),
 "leben-am-teich": ("2027-04-02", "1–4", "Tiere und Natur", "Wie wird aus einer Kaulquappe ein Frosch?", ["Tiere und Pflanzen am Teich", "Vom Laich zum Frosch", "Wie Fische atmen", "Was Enten besonders macht"],
   "Teich und Frosch Grundschule – Arbeitsblätter mit Lösung", "Vom Laich zum Frosch: Die Kinder ordnen die Verwandlung und lernen Fische, Enten und Seerosen kennen. Passt gut in den Frühling."),
 "europa": ("2027-04-17", "3–4", "Europa", "Warum hat die Europaflagge zwölf Sterne?", ["Europa auf der Karte zeigen", "Europa und EU unterscheiden", "Die Flagge erklären", "Den Euro einordnen"],
   "Europa Grundschule – Arbeitsblätter zum Europatag", "Zum Europatag am 9. Mai: Kontinent, EU, Flagge und Euro für Klasse 3 und 4. Unterrichtseinheit mit Lösungen."),
 "naturschutz": ("2027-05-12", "3–4", "Naturschutz", "Warum darf ich hier keine Blumen pflücken?", ["Was Naturschutz bedeutet", "Die Rote Liste", "Regeln im Schutzgebiet", "Eigene Ideen für die Klasse"],
   "Naturschutz Grundschule – Arbeitsblätter Klasse 3 und 4", "Rote Liste, Schutzgebiet und Regeln: Die Kinder verstehen, warum es sie gibt, und sammeln eigene Ideen."),
 "sicher-am-wasser": ("2027-05-29", "1–4", "Sicherheit", "Reichen Schwimmflügel, um allein zu baden?", ["Wichtige Baderegeln", "Grenzen von Schwimmhilfen", "Kindersitz im Auto", "Der Helm sitzt richtig"],
   "Baderegeln Grundschule – Arbeitsblätter vor den Ferien", "Nein – Kinder baden nie ohne Aufsicht. Baderegeln, Kindersitz und Helm: ein wichtiges Thema vor den Sommerferien. Mit Lösungen."),
 "plastik": ("2027-06-12", "1–4", "Umwelt", "Wie lange bleibt eine Plastiktüte im Meer?", ["Woraus Plastik gemacht wird", "Gefahren für Tiere", "Was Mikroplastik ist", "Ideen gegen Plastikmüll"],
   "Plastikmüll Grundschule – Arbeitsblätter mit Lösung", "Plastik verrottet nicht und bleibt sehr lange in der Natur. Die Kinder erfahren, warum das für Tiere gefährlich ist, und sammeln eigene Ideen."),
 "schulweg": ("2027-07-24", "1–4", "Schulweg", "Ist der kürzeste Weg auch der beste?", ["Den sichersten Weg finden", "Richtig über die Straße", "Gut sichtbar sein", "Genug Zeit einplanen"],
   "Sicherer Schulweg Grundschule – Arbeitsblätter zum Schulstart", "Nicht der kürzeste, sondern der sicherste Weg zählt. Ein Thema für die ersten Schulwochen, mit Lösungen."),
 "freundschaft": ("2027-08-14", "1–4", "Zusammenleben", "Was macht einen guten Freund aus?", ["Was Freunde verbindet", "Einander helfen", "Streit und Vertragen", "Selbst freundlich handeln"],
   "Freundschaft Grundschule – Arbeitsblätter für den Schulanfang", "Helfen, vertrauen, wieder vertragen: ein schönes Thema, wenn die Klasse neu zusammenwächst."),
 "samen-fruechte": ("2027-08-28", "1–4", "Pflanzen", "Wie kommt der Löwenzahn auf die Mauer?", ["Samen oder Frucht?", "Was im Samen steckt", "Wie Samen reisen", "Vorsicht bei wilden Beeren"],
   "Samen und Früchte Grundschule – Arbeitsblätter mit Lösung", "Mit Schirmchen, Flügeln oder Haken: So reisen Samen. Ein schönes Thema für Spätsommer und Herbst."),
 "erntedank": ("2027-09-04", "1–4", "Feste im Herbst", "Wofür sagen Menschen im Herbst Danke?", ["Was Erntedank bedeutet", "Bräuche: Altar und Erntekrone", "Erntefest anderer Religionen", "Eigene Danke-Ideen"],
   "Erntedank Grundschule – Arbeitsblätter mit Lösung", "Erntekrone, Ernte und Herbstbräuche: Unterrichtseinheit zu Erntedank mit Lösungen."),
 "polizei": ("2027-10-06", "1–4", "Berufe und Helfer", "Was macht die Polizei den ganzen Tag?", ["Aufgaben der Polizei", "Wann man die 110 wählt", "Polizei im Straßenverkehr", "110 oder 112?"],
   "Polizei Grundschule – Arbeitsblätter mit Lösung", "Helfen, schützen, Spuren suchen: Die Kinder lernen die Aufgaben der Polizei kennen und üben, wann man die 110 wählt."),
 "schokolade": ("2027-10-23", "3–4", "Kakao", "Wächst Schokolade auf Bäumen?", ["Der Weg der Kakaobohne", "Wo Kakao wächst", "Schritte in der Fabrik", "Harte Arbeit bei der Ernte"],
   "Schokolade Grundschule – von der Bohne zur Tafel", "Vom Kakaobaum über das Rösten bis zur Tafel: Unterrichtseinheit für Klasse 3 und 4 mit Lösungen."),
}

# Themenreihen: (Datum, Klassen, Überschrift, Unterzeile, Themen, Bild, Pin-Titel, Beschreibung)
REIHE = " So geht’s: 2 bis 5 Themen verbinden, gemeinsamer Einstieg, eigene Blätter je Thema, eine Lernkontrolle am Ende – etwa 13 bis 17 Arbeitsblätter mit Lösungen."
TR = [
 ("2027-01-19", "1–4", "Ein Thema reicht nicht?", "Verbinde 2 bis 5 Sachthemen zu einer Reihe", ["Themen auswählen", "Ein gemeinsamer Einstieg", "Eigene Blätter je Thema", "Eine Lernkontrolle am Ende"], "themenreihe-uebersicht",
  "Unterrichtsreihe Sachunterricht selbst zusammenstellen", "Im Sachunterricht-Creator kannst du Themen kombinieren. 30 Reihen sind schon fertig – oder du stellst deine eigene zusammen."),
 ("2027-01-28", "1–4", "Vom Bauernhof auf den Teller", "Drei Themen, eine Unterrichtsreihe", ["Landwirtschaft", "Vom Feld zum Teller", "Saisonale Lebensmittel"], "sachunterricht-landwirtschaft",
  "Bauernhof Unterrichtsreihe Grundschule – mit Leseprobe", "Übersicht und die ersten zwei Blätter mit Lösung gibt es kostenlos zum Anschauen."),
 ("2027-02-07", "3–4", "Sonne, Mond und Sterne", "Vier Themen, eine Unterrichtsreihe", ["Sonne und Tageslicht", "Tag und Nacht", "Mond und Mondphasen", "Sterne und Himmel"], "sachunterricht-mond",
  "Sonne, Mond und Sterne – Unterrichtsreihe Klasse 3 und 4", "Vom Tageslicht bis zum Sternenhimmel in einer zusammenhängenden Reihe."),
 ("2027-02-17", "1–4", "Stell deine eigene Reihe zusammen", "Aus 194 Sachthemen für Klasse 1–4", ["Zum Beispiel: Wald", "+ Eichhörnchen", "+ Müll vermeiden", "= deine Waldwoche"], "sachunterricht-wiese",
  "Sachunterricht planen: Themen frei kombinieren", "Du kennst deine Klasse am besten: Wähle die Themen, die zusammenpassen, und der Creator baut eine Reihe daraus."),
 ("2027-03-01", "3–4", "Strom entdecken", "Vier Themen, eine Unterrichtsreihe", ["Strom im Alltag", "Der Stromkreis", "Leiter und Nichtleiter", "Batterien"], "sachunterricht-stromkreis",
  "Strom Grundschule – Unterrichtsreihe für Klasse 3 und 4", "Vom Lichtschalter bis zur Batterie: vier Themen, die aufeinander aufbauen."),
 ("2027-03-24", "2–4", "Bienen, Blüten und Wiese", "Drei Themen, eine Unterrichtsreihe", ["Die Bienen", "Die Blüte", "Die Wiese"], "sachunterricht-bienen",
  "Bienen und Wiese – Unterrichtsreihe Grundschule Frühling", "Drei Frühlingsthemen, die zusammengehören."),
 ("2027-04-08", "1–4", "Fit fürs Fahrrad", "Drei Themen, eine Unterrichtsreihe", ["Das Fahrrad", "Sicher mit dem Fahrrad", "Verkehrszeichen"], "sachunterricht-fahrrad",
  "Fahrrad Grundschule – Unterrichtsreihe mit Arbeitsblättern", "Fahrrad, Regeln und Verkehrszeichen in einer Reihe – passt gut in die Zeit der Radfahrausbildung."),
 ("2027-05-22", "1–4", "Müll und Recycling", "Vier Themen, eine Unterrichtsreihe", ["Müll vermeiden", "Mülltrennung", "Papier und Recycling", "Glas und Recycling"], "sachunterricht-muelltrennung",
  "Müll und Recycling – Unterrichtsreihe Grundschule", "Vermeiden, trennen, wiederverwerten: vier Themen für eine Umweltwoche."),
 ("2027-09-10", "3–4", "Reise ins Mittelalter", "Vier Themen, eine Unterrichtsreihe", ["Das Mittelalter", "Burg und Ritter", "Leben in der Stadt", "Alte Berufe"], "sachunterricht-burg-ritter",
  "Mittelalter Grundschule – Unterrichtsreihe Klasse 3 und 4", "Ritter, Stadtleben und alte Berufe in einer Reihe."),
]
KS = "Für Kinder, die Ruhe, Überblick und kleine Schritte brauchen. Auf jeder Übungsseite steht, wie du begleitest. Gedrucktes Heft bei Amazon, auf der Buchseite kannst du 6 echte Seiten ansehen."
BU = [
 ("BU39", "2027-01-05", "cover", "mathe-ueben-zu-hause-grundschule", "Mathe Klasse 1 mit klarer Struktur", "kleine Schritte, jede Seite gleich aufgebaut", ["mathe-1-ks-cover"], "120 Seiten", ["wenig Aufgaben je Seite", "alle Lösungen"],
  "Mathe Klasse 1 in kleinen Schritten – Übungsheft mit klarer Struktur", "Über 70 kleine Schritte: anschauen, zusammen, allein, fertig. " + KS, "mathe-klasse-1-mit-klarer-struktur"),
 ("BU40", "2027-01-13", "cover", "lesen-und-rechtschreibung-ueben-grundschule", "Lesen und Schreiben Klasse 1 mit klarer Struktur", "ein Buchstabe nach dem anderen", ["lesen-1-ks-cover"], "108 Seiten", ["wenig Aufgaben je Seite", "alle Lösungen"],
  "Lesen lernen Klasse 1 ohne Überforderung – Heft mit klarer Struktur", "Über 60 kleine Schritte, jede Seite gleich aufgebaut. " + KS, "lesen-schreiben-klasse-1-mit-klarer-struktur"),
 ("BU41", "2027-01-31", "einblick", "adhs-und-autismus-lernen-zu-hause", "Mathe üben ohne volle Blätter", "Blick ins Heft: Klasse 1 mit klarer Struktur", ["mathe-1-ks-s2", "mathe-1-ks-s3"], "echte Seiten", ["viel Platz", "keine Ablenkung", "alle Lösungen"],
  "Mathe Klasse 1 reizarm üben – Blick ins Heft", "Zahlenhaus und Zahlenstrahl: So ruhig sieht eine Übungsseite aus. " + KS, "mathe-klasse-1-mit-klarer-struktur"),
 ("BU42", "2027-02-10", "einblick", "adhs-und-autismus-lernen-zu-hause", "Lesen lernen, Schritt für Schritt", "Blick ins Heft: Klasse 1 mit klarer Struktur", ["lesen-1-ks-s2", "lesen-1-ks-s3"], "echte Seiten", ["viel Platz", "keine Ablenkung", "alle Lösungen"],
  "Lesen lernen Klasse 1 reizarm – Blick ins Heft", "Silbe für Silbe zum Wort: So ruhig sieht eine Übungsseite aus. " + KS, "lesen-schreiben-klasse-1-mit-klarer-struktur"),
]


def liste():
    aus = []
    for n, (slug, (datum, kl, marke, frage, ziele, titel, text)) in enumerate(SU.items(), 1):
        aus.append(dict(id=f"SU{n:02d}", gruppe="sachunterricht-auswahl", datum=datum, feed=KLASSE, art="themen", fuss="lehrkraft", fuer="für Lehrkräfte", marke=f"Sachunterricht · Klasse {kl}",
                        kopf=frage, unter=f"{marke}: Unterrichtseinheit mit Lösungen", bild=Q + f"sachunterricht-{slug}.webp", abzeichen=f"Klasse {kl}", vorspann="Das lernen die Kinder:",
                        themen=ziele, hinweis="Einstieg kostenlos als PDF, mit Lösung", chips=["mit Lösungen", "Fakten mit Quellen"], titel=titel,
                        beschreibung=text + " Übersicht und die ersten Blätter sind kostenlos als PDF, ohne Anmeldung.", hashtags="#Sachunterricht #Grundschule #Unterrichtsmaterial #Arbeitsblätter #Lernolotl",
                        link=f"{B}/arbeitsblaetter/sachunterricht/sachunterricht-{slug}/"))
    for n, (datum, kl, kopf, unter, themen, bild, titel, text) in enumerate(TR, 1):
        aus.append(dict(id=f"TR{n:02d}", gruppe="themenreihen", datum=datum, feed=KLASSE, art="themen", fuss="reihe", fuer="für Lehrkräfte", marke="Sachunterricht · Themenreihe", kopf=kopf, unter=unter,
                        bild=Q + bild + ".webp", abzeichen=f"Klasse {kl}", vorspann="So geht es:" if n == 1 else "So könnte sie aussehen:" if n == 4 else "Diese Themen gehören dazu:", themen=themen,
                        hinweis="Auch eigene Reihen: 2 bis 5 Themen", chips=["13–17 Arbeitsblätter", "mit Lösungen"], titel=titel, beschreibung=text + REIHE,
                        hashtags="#Sachunterricht #Unterrichtsreihe #Grundschule #Lehrerleben #Lernolotl", link=f"{B}/arbeitsblaetter/sachunterricht/#themenreihen"))
    for nr, datum, art, feed, kopf, unter, bilder, abz, chips, titel, text, slug in BU:
        b = [Q + x + ".webp" for x in bilder]
        aus.append(dict(id=nr, gruppe="buecher", datum=datum, feed=feed, art=art, fuss="klar", fuer="für Eltern", marke="Lernolotl Übungsheft", kopf=kopf, unter=unter, bild=b[0], seiten=b, abzeichen=abz, chips=chips,
                        titel=titel, beschreibung=text, hashtags="#Klasse1 #Grundschule #LernenZuHause #KlareStruktur #Lernolotl", link=f"{B}/uebungshefte/{slug}/"))
    return aus


def main():
    plan = json.load(open("pins/plan.json", encoding="utf-8"))
    namen = {p["feed"]: p["pinnwand"] for p in plan["pins"]}
    neu = []
    for p in liste():
        assert len(p["titel"]) <= 100 and len(p["beschreibung"]) + 2 + len(p["hashtags"]) <= 500, (p["id"], len(p["beschreibung"]))
        pfad = f"pins/bilder/{p['id']}.jpg"
        bp.pin_bauen(p, FUSS, os.getcwd()).save(pfad, "JPEG", quality=84, progressive=True)
        neu.append({"id": p["id"], "gruppe": p["gruppe"], "pinnwand": namen[p["feed"]], "feed": p["feed"], "titel": p["titel"], "beschreibung": p["beschreibung"],
                    "hashtags": p["hashtags"], "link": p["link"], "bild": pfad, "datum": p["datum"], "nur_wenn_online": True})
    ids = {p["id"] for p in neu}
    plan["pins"] = [p for p in plan["pins"] if p["id"] not in ids] + neu
    with open("pins/plan.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neu)} Pins; insgesamt {len(plan['pins'])}.")


if __name__ == "__main__":
    main()
