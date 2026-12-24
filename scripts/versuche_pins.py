#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pins VS01–VS10 für den Pin-Autopilot, 24.12.2026: Versuche und Forscheraufträge im Sachunterricht.
Eine Kinderfrage je Pin, dazu ein Vorschaubild, auf dem Material und Schritte schon im Bild unkenntlich sind (pins/quellen/versuche/).
Die Anleitung selbst steht in keinem Pin. Ziel: Abschnitt „Versuch“ auf der Themenseite (erscheint nach der Freigabe im Admin).
Aufruf im Repository:  python3 scripts/versuche_pins.py   (gleiche ID = wird ersetzt)
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buch_pins as bp  # noqa: E402
import creator_pins  # noqa: E402,F401  (stellt die Schriften aus fonts/ ein)

B = "https://creator.lernolotl.de/arbeitsblaetter/sachunterricht/"
FEED = "klassenfuehrung-und-organisation-grundschule"
FUSS = {"versuch": {"spruch": ["Vermuten, probieren,", "staunen."], "zeile": "78 Versuche und Forscheraufträge", "adresse": "creator.lernolotl.de", "figur": "lernolotl-happy.png"}}
SO = ["Erst vermuten", "Selbst ausprobieren", "Ergebnis eintragen", "Gemeinsam erklären"]
ENDE = " Im Creator gibt es dazu ein Versuchsblatt mit Material, Schritten, Sicherheitshinweisen für die Lehrkraft und Lösung."

# Datum, Klassen, Marke, Frage, Unterzeile, Bild, Seite, Pin-Titel, Beschreibung, Schlagwort
PINS = [
 ("2027-01-21", "1–4", "Versuche", "Versuch geplant, aber keine Zeit?", "78 fertige Versuche für den Sachunterricht", "T020", "#versuche",
  "Versuche Sachunterricht Grundschule – 78 fertige Versuchsblätter", "Magnet, Wasser, Pflanzen, Strom: einfache Versuche mit Dingen aus Schule und Haushalt, ohne Feuer und ohne Strom aus der Steckdose.", "Versuche"),
 ("2027-02-03", "2–4", "Bauen", "Wie viel trägt ein Blatt Papier?", "Versuch: Wie wird eine Papierbrücke stark?", "T054", "sachunterricht-bruecken-bauen/#versuch",
  "Papierbrücke bauen – Versuch für die Grundschule Klasse 2 bis 4", "Die Kinder finden heraus, wie eine Brücke aus Papier stark wird.", "Bauen"),
 ("2027-02-13", "2–4", "Schall", "Kannst du ein Geräusch sehen?", "Versuch: Tanzender Reis", "T019", "sachunterricht-schall-hoeren/#versuch",
  "Schall sichtbar machen – Versuch für die Grundschule", "Töne hört man. Aber kann man sie auch sehen? Ein kurzer Versuch von etwa 10 Minuten.", "Schall"),
 ("2027-02-26", "3–4", "Strom", "Wann leuchtet die Lampe?", "Versuch zum Stromkreis mit Batterie", "T062", "sachunterricht-stromkreis/#versuch",
  "Stromkreis Versuch Grundschule – Klasse 3 und 4", "Die Kinder probieren mit Batterie, Kabel und Lämpchen aus, wann der Stromkreis geschlossen ist.", "Stromkreis"),
 ("2027-03-12", "1–4", "Pflanzen", "Was braucht ein Samen zum Keimen?", "Versuch mit Kresse, eine Woche beobachten", "T040", "sachunterricht-keimung/#versuch",
  "Kresse Versuch Grundschule – Keimung beobachten", "Braucht Kresse Erde, Licht, Wasser oder Wärme? Die Kinder vergleichen und schreiben auf, was sie jeden Tag sehen.", "Kresse"),
 ("2027-04-11", "1–4", "Tiere", "Wie kriecht der Regenwurm?", "Forscherauftrag mit lebenden Tieren", "T046", "sachunterricht-regenwuermer/#versuch",
  "Regenwurm beobachten – Forscherauftrag für die Grundschule", "Behutsam beobachten und danach wieder in die Erde setzen: ein Forscherauftrag für den Frühling.", "Regenwurm"),
 ("2027-04-25", "1–4", "Teich", "Warum bleibt die Ente trocken?", "Ein Versuch von 10 Minuten", "T015", "sachunterricht-leben-am-teich/#versuch",
  "Warum wird die Ente nicht nass? Versuch für die Grundschule", "Die Ente schwimmt den ganzen Tag und wird trotzdem nicht nass. Ein kurzer Versuch zeigt, warum.", "Ente"),
 ("2027-06-05", "2–4", "Sonne", "Schwarz oder Weiß: Was wird wärmer?", "Versuch für einen sonnigen Tag", "T031", "sachunterricht-sonne/#versuch",
  "Sonne Versuch Grundschule – Welche Farbe wird wärmer?", "Ein Versuch für draußen, sobald die Sonne scheint. Vorher vermuten, danach vergleichen.", "Sonne"),
 ("2027-09-17", "1–4", "Samen", "Welcher Samen fliegt länger?", "Versuch für Spätsommer und Herbst", "T038", "sachunterricht-samen-fruechte/#versuch",
  "Fliegende Samen – Versuch für die Grundschule im Herbst", "Manche Samen segeln, manche fallen. Die Kinder finden heraus, woran das liegt.", "Samen"),
 ("2027-10-14", "1–4", "Schulweg", "Wen sieht man im Dunkeln?", "Versuch zu heller Kleidung und Reflektoren", "T143", "sachunterricht-sicher-zu-fuss/#versuch",
  "Gut sichtbar im Dunkeln – Versuch für die Grundschule", "Passend zur dunklen Jahreszeit: Die Kinder vergleichen, welche Kleidung man im Dunkeln am besten sieht.", "Schulweg"),
]


def liste():
    aus = []
    for n, (datum, kl, marke, frage, unter, bild, seite, titel, text, tag) in enumerate(PINS, 1):
        aus.append(dict(id=f"VS{n:02d}", gruppe="versuche", datum=datum, feed=FEED, art="themen", fuss="versuch", fuer="für Lehrkräfte", marke=f"Sachunterricht · {marke}",
                        kopf=frage, unter=unter, bild=f"pins/quellen/versuche/{bild}.webp", abzeichen=f"Klasse {kl}", vorspann="So arbeiten die Kinder:", themen=SO,
                        hinweis="Fertiges Versuchsblatt im Creator", chips=["mit Lösung", "mit Sicherheitshinweisen"], titel=titel, beschreibung=text + ENDE,
                        hashtags=f"#Sachunterricht #Grundschule #{tag} #Experimente #Lernolotl".replace("#Versuche #Experimente", "#Versuche #Unterrichtsmaterial"), link=B + seite))
    return aus


def main():
    plan = json.load(open("pins/plan.json", encoding="utf-8"))
    namen = {p["feed"]: p["pinnwand"] for p in plan["pins"]}
    neu = []
    for p in liste():
        assert len(p["titel"]) <= 100 and len(p["beschreibung"]) + 2 + len(p["hashtags"]) <= 500, p["id"]
        pfad = f"pins/bilder/{p['id']}.jpg"
        bp.pin_bauen(p, FUSS, os.getcwd()).save(pfad, "JPEG", quality=84, progressive=True)
        neu.append({"id": p["id"], "gruppe": p["gruppe"], "pinnwand": namen[p["feed"]], "feed": p["feed"], "titel": p["titel"], "beschreibung": p["beschreibung"],
                    "hashtags": p["hashtags"], "link": p["link"], "bild": pfad, "datum": p["datum"], "nur_wenn_online": True, "nur_wenn_text": "<!--VERSUCH-->"})
    ids = {p["id"] for p in neu}
    plan["pins"] = [p for p in plan["pins"] if p["id"] not in ids] + neu
    with open("pins/plan.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neu)} Pins; insgesamt {len(plan['pins'])}.")


if __name__ == "__main__":
    main()
