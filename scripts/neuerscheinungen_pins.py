#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Buch-Pins ab BU43 (29.12.2026): neu erschienene Schulhefte und die Reihe „Die kleinen Entdecker“.
Ablauf bei jedem neuen Buch: siehe pins/LIESMICH.md, Abschnitt „Neues Buch erschienen“.

  SCHULE     je Heft 3 Pins (Cover, Blick ins Heft, Themen). Neues Heft: Block anhaengen, naechste BU-Nummern nehmen.
  ENTDECKER  je Band 1 Pin mit dem echten Cover, zur passenden Jahreszeit.
  AUSMAL     je Ausmalbuch 4 Pins (Cover, Blick ins Buch, kostenloses Ausmalbild, Themen). Neuer Band: Block anhaengen.

Das Datum ist ein Wunschtermin. Ist ein Pin noch nicht im Plan, rutscht er auf den naechsten Tag, an dem hoechstens
MAX_AM_TAG Pins stehen und kein anderer Buch-Pin. Schon eingeplante Pins behalten ihr Datum.
Aufruf im Repository:  python3 scripts/neuerscheinungen_pins.py
"""
import collections
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import buch_pins as bp  # noqa: E402
import creator_pins  # noqa: E402,F401  (stellt die Schriften aus fonts/ ein)

MAX_AM_TAG = 7
Q = "pins/quellen/buecher/"
HEFT = "https://creator.lernolotl.de/uebungshefte/"
ENG, LESEN = "englisch-grundschule-ueben-zu-hause", "lesen-und-rechtschreibung-ueben-grundschule"
DAZ_L, DAZ_F = "daz-unterrichtsmaterial-grundschule", "deutsch-lernen-zu-hause-daz-fuer-familien"
TIPPS = "lernen-zu-hause-tipps-fuer-grundschuleltern"
EE = "bilder/buecher/einfach-erklaert/"
SCHAU = " Gedrucktes Heft bei Amazon, auf der Buchseite kannst du 6 echte Seiten ansehen."

FUESSE = json.load(open("pins/buch_pins.json", encoding="utf-8"))["fusszeilen"]
FUESSE["entdecker"] = {"spruch": ["Fragen, ausprobieren,", "entdecken."], "zeile": "25 Tage · fast immer Haushaltsmaterial", "adresse": "lernolotl.de/buecher", "figur": "lernolotl-happy.png"}

# (ID, Wunschtermin, Art, Pinnwand-Feed, Kopf, Unterzeile, Bilder, Abzeichen, Chips, Themen, Pin-Titel, Beschreibung, Hashtags, Seite, fuer)
E4, D3, D4, Z2 = "englisch-klasse-4-einfach-erklaert", "deutsch-klasse-3-einfach-erklaert", "deutsch-klasse-4-einfach-erklaert", "daz-deutsch-lernen-mit-bildern-band-2"
TE, T3, T4 = "#Englisch #EnglischKlasse4 #Grundschule #LernenZuHause #Lernolotl", "#Deutsch #DeutschKlasse3 #Grundschule #LernenZuHause #Lernolotl", "#Deutsch #DeutschKlasse4 #Grundschule #LernenZuHause #Lernolotl"
TZ = "#DaZ #DeutschAlsZweitsprache #Grundschule #DeutschLernen #Lernolotl"
SCHULE = [
 ("BU43", "2027-01-02", "cover", ENG, "Englisch Klasse 4 – zu Hause üben", "mit Erklärung für dich", [EE + "englisch-4.webp"], "Neu", ["45 Arbeitsblätter", "alle Lösungen", "Elternseiten"], [],
  "Englisch Klasse 4 üben – Übungsheft mit Elternseiten", "Uhrzeit, Tagesablauf, Hobbys, Zuhause: 15 Themen aus Klasse 4 mit 45 Übungsblättern in drei Stufen. Zu jedem Thema erklärt dir eine Elternseite, wie du hilfst – auch ohne gutes Englisch." + SCHAU, TE, E4, "für Eltern"),
 ("BU44", "2027-01-06", "cover", DAZ_L, "Deutsch lernen mit Bildern 2", "DaZ-Heft: vom Wort zum Satz", ["bilder/buecher/daz-2/cover.webp"], "mit Unterrichtslizenz", ["45 Arbeitsblätter", "der · die · das", "alle Lösungen"], [],
  "DaZ-Übungsheft Band 2: erste Sätze auf Deutsch", "Die ersten Wörter sitzen? Dann kommen Sätze: „Das ist …“, „Ich sehe …“, „Hier sind …“. 15 Themen, 45 Blätter in drei Stufen, dazu Erzählen im Perfekt. Mit Unterrichtslizenz: Lehrkräfte dürfen für ihre feste Lerngruppe kopieren." + SCHAU, TZ, Z2, "für Lehrkräfte"),
 ("BU45", "2027-01-09", "cover", LESEN, "Deutsch Klasse 3 – zu Hause üben", "Grammatik und Rechtschreibung, verständlich erklärt", [EE + "deutsch-3.webp"], "Leseprobe online", ["45 Arbeitsblätter", "alle Lösungen", "Elternseiten"], [],
  "Deutsch Klasse 3 üben – Übungsheft mit Elternseiten", "Zeitformen, wörtliche Rede, doppelte Mitlaute, ie und ck: 15 Themen mit 45 Übungsblättern in drei Stufen. Vor jedem Thema zeigt dir eine Elternseite, wie du es erklärst." + SCHAU, T3, D3, "für Eltern"),
 ("BU46", "2027-01-12", "cover", LESEN, "Deutsch Klasse 4 – zu Hause üben", "vor Klasse 5 das Wichtigste wiederholen", [EE + "deutsch-4.webp"], "Leseprobe online", ["45 Arbeitsblätter", "alle Lösungen", "Elternseiten"], [],
  "Deutsch Klasse 4 üben – Übungsheft mit Elternseiten", "Die vier Fälle, Satzglieder, das oder dass: 15 Themen mit 45 Übungsblättern in drei Stufen. Vor jedem Thema zeigt dir eine Elternseite, wie du es erklärst." + SCHAU, T4, D4, "für Eltern"),
 ("BU47", "2027-01-16", "einblick", ENG, "What’s the time? So übt ihr es", "ein Blick ins Heft „Englisch Klasse 4“", [Q + "englisch-4-s2.webp", Q + "englisch-4-s4.webp"], "echte Seiten", ["Elternseite", "3 Stufen", "mit Lösungen"], [],
  "Uhrzeit auf Englisch üben – Blick ins Heft Klasse 4", "„Half past three“ heißt halb vier – hier stolpern viele Kinder. Links die Elternseite mit Erklärung und Spielideen, rechts das leichte Übungsblatt." + SCHAU, TE, E4, "für Eltern"),
 ("BU48", "2027-01-20", "einblick", DAZ_F, "Vom Wort zum ganzen Satz", "ein Blick ins DaZ-Heft, Band 2", [Q + "daz-2-s3.webp", Q + "daz-2-s4.webp"], "echte Seiten", ["Satzspeicher", "3 Stufen", "mit Lösungen"], [],
  "Erste deutsche Sätze üben – mit Bildern und Satzspeicher", "Links der Satzspeicher: Dein Kind tauscht nur das Wort aus, der Satz bleibt gleich. Rechts das leichte Blatt dazu. Die Elternseiten sind in einfacher Sprache geschrieben." + SCHAU, TZ, Z2, "für Familien"),
 ("BU49", "2027-01-24", "einblick", LESEN, "Zeitformen erklären und üben", "ein Blick ins Heft „Deutsch Klasse 3“", [Q + "deutsch-3-s2.webp", Q + "deutsch-3-s4.webp"], "echte Seiten", ["Elternseite", "3 Stufen", "mit Lösungen"], [],
  "Zeitformen Klasse 3 üben – Elternseite und Übungsblatt", "Heute spiele ich, gestern spielte ich: Links steht, wie du deinem Kind Zeitformen erklärst und wo viele stolpern. Rechts das leichte Übungsblatt." + SCHAU, T3, D3, "für Eltern"),
 ("BU50", "2027-01-27", "einblick", LESEN, "das oder dass? Mit einem Trick", "ein Blick ins Heft „Deutsch Klasse 4“", [Q + "deutsch-4-s2.webp", Q + "deutsch-4-s4.webp"], "echte Seiten", ["Elternseite", "3 Stufen", "mit Lösungen"], [],
  "das oder dass? Trick und Übungsblatt für Klasse 4", "Passt „dieses“, „jenes“ oder „welches“? Dann schreibt man „das“, sonst „dass“. Links die Elternseite mit dem Trick, rechts das leichte Übungsblatt." + SCHAU, T4, D4, "für Eltern"),
 ("BU51", "2027-02-03", "themen", ENG, "Englisch Klasse 4: Was kommt dran?", "wichtige Themen im Überblick", [EE + "englisch-4.webp"], "Klasse 4", ["Elternseiten", "3 Stufen", "mit Lösungen"], ["What’s the time?", "My day und Hobbies", "My house und My town", "Weather and seasons"],
  "Was lernt mein Kind in Englisch Klasse 4? Wichtige Themen", "Wochentage und Monate, Uhrzeit, Tagesablauf, Hobbys, Haus, Stadt, Wetter und mehr: Diese Themen übt ihr im Heft „Englisch Klasse 4 – einfach erklärt“ – mit Elternseite und Lösungen." + SCHAU, TE, E4, "für Eltern"),
 ("BU52", "2027-02-08", "themen", LESEN, "Deutsch Klasse 3: Was kommt dran?", "wichtige Themen im Überblick", [EE + "deutsch-3.webp"], "Klasse 3", ["Elternseiten", "3 Stufen", "mit Lösungen"], ["Nomen, Verben, Adjektive", "Zeitformen", "Wörtliche Rede", "Wörter mit ie, ck und tz"],
  "Was lernt mein Kind in Deutsch Klasse 3? Wichtige Themen", "Wortarten, Zeitformen, Subjekt und Prädikat, wörtliche Rede, Rechtschreibung und Lesen: Diese Themen übt ihr im Heft „Deutsch Klasse 3 – einfach erklärt“ – mit Elternseite und Lösungen." + SCHAU, T3, D3, "für Eltern"),
 ("BU53", "2027-02-14", "themen", LESEN, "Fit in Deutsch vor Klasse 5", "wichtige Themen aus Klasse 4", [EE + "deutsch-4.webp"], "Klasse 4", ["Elternseiten", "3 Stufen", "mit Lösungen"], ["Die vier Fälle", "Satzglieder", "das oder dass?", "Lesen und verstehen"],
  "Deutsch vor der weiterführenden Schule wiederholen", "Die vier Fälle, Satzglieder, Zeitformen, das oder dass, Lesen: Diese Themen aus Klasse 4 könnt ihr vor dem Wechsel in Ruhe wiederholen – mit Elternseite zu jedem Thema und allen Lösungen." + SCHAU, T4, D4, "für Eltern"),
 ("BU54", "2027-02-21", "themen", DAZ_L, "DaZ: Was kommt nach den Wörtern?", "Satzmuster mit Bildern", ["bilder/buecher/daz-2/cover.webp"], "Band 2", ["Unterrichtslizenz", "3 Stufen", "mit Lösungen"], ["Das ist … / Ich sehe …", "Mehrzahl im Satz", "Erzählen im Perfekt", "Gegenteile"],
  "DaZ Grundschule: vom Wortschatz zu ersten Sätzen", "Feste Satzmuster geben Sicherheit: „Das ist der Hund.“ – „Ich sehe einen Hund.“ – „Hier sind zwei Hunde.“ Dazu Perfekt, Lies und male, Gegenteile. Mit Unterrichtslizenz für die feste Lerngruppe." + SCHAU, TZ, Z2, "für Lehrkräfte"),
]

# Die kleinen Entdecker: Band: (Wunschtermin, Kopf, Unterzeile, Alter, Pin-Titel, erster Satz, Hashtag)
ENTDECKER = {
 4: ("2027-01-18", "Koch-Tester", "25 Kochabenteuer für Kinder", 4, "Kochen mit Kindern: Rezepte aus aller Welt ausprobieren", "Gemeinsam kochen, probieren und bewerten – mit Rezepten aus aller Welt.", "#KochenMitKindern"),
 5: ("2027-01-26", "Spiele-Tage", "25 Tage, an denen ihr Spiele testet", 4, "Spiele testen mit Kindern: 25 Ideen für Regentage", "Welches Spiel macht am meisten Spaß – und warum? Kinder testen, vergleichen und entscheiden selbst.", "#SpieleFürKinder"),
 6: ("2027-02-01", "Prinzessinnen-Tage", "25 königliche Abenteuer", 4, "Prinzessinnen-Ideen für Kinder ab 4: 25 Abenteuer", "25 königliche Abenteuer zum Mitmachen, ausprobieren und Weitererzählen.", "#Prinzessin"),
 15: ("2027-02-05", "Feen- und Einhorn-Tage", "25 zauberhafte Ideen zum Mitmachen", 4, "Feen und Einhörner: 25 Mitmach-Ideen für Kinder ab 4", "Für Kinder, die Einhörner lieben: 25 Tage zum Basteln, Fragen und Ausprobieren.", "#Einhorn"),
 16: ("2027-02-12", "Magie und Zauberschule", "25 Tage Zauberschule für zu Hause", 5, "Zaubern lernen für Kinder: 25 Tage Zauberschule", "25 Tage Zauberschule: Schritt für Schritt werden aus Kindern kleine Zauberschüler:innen.", "#ZaubernLernen"),
 23: ("2027-02-20", "Drachen-Tage", "25 Drachen- und Ritter-Abenteuer", 5, "Drachen und Ritter: 25 Abenteuer für Kinder ab 5", "Mut, Fantasie und kluge Köpfe: 25 Drachen- und Ritter-Abenteuer für zu Hause.", "#Drachen"),
 21: ("2027-02-28", "Experimente-Tage", "25 Mini-Experimente für zu Hause", 5, "Experimente für Kinder ab 5: 25 Ideen mit Alltagsmaterial", "Kleine Versuche mit Alltagsmaterial: erst vermuten, dann ausprobieren, dann erklären.", "#ExperimenteFürKinder"),
 22: ("2027-03-07", "Detektiv-Tage", "25 Fälle für kleine Spürnasen", 5, "Detektivspiele für Kinder ab 5: 25 Ideen für zu Hause", "Hinweise sammeln, Spuren lesen, Schlüsse ziehen: 25 Tage für kleine Spürnasen.", "#Detektiv"),
 19: ("2027-03-14", "Garten-Tage", "25 Ideen für Garten und Balkon", 5, "Gärtnern mit Kindern: 25 Ideen für Garten und Balkon", "Säen, gießen, beobachten: Kinder gestalten Garten oder Balkon mit und verstehen, warum etwas wächst.", "#GärtnernMitKindern"),
 26: ("2027-03-20", "Jahreszeiten-Tage", "25 Abenteuer durch das ganze Jahr", 6, "Jahreszeiten entdecken: 25 Ideen für Kinder ab 6", "Frühling, Sommer, Herbst und Winter: 25 Abenteuer begleiten euch durch den Jahreskreis.", "#Jahreszeiten"),
 1: ("2027-03-27", "Forscher-Tage im Wald", "25 Waldabenteuer für Kinder", 4, "Wald entdecken mit Kindern: 25 Ideen ab 4 Jahren", "Baumdetektive, Spuren und Rinde: 25 Waldabenteuer für den nächsten Spaziergang.", "#WaldMitKindern"),
 25: ("2027-04-04", "Wetter-Tage", "25 Wetter-Rätsel und Experimente", 6, "Wetter verstehen für Kinder: 25 Experimente und Ideen", "Warum regnet es, woher kommt der Wind? 25 Tage mit Wetterphänomenen und Experimenten.", "#Wetter"),
 7: ("2027-04-10", "Baustelle", "25 Bau-Abenteuer für Kinder", 4, "Baustelle für Kinder: 25 Bau-Abenteuer ab 4 Jahren", "Bauen, messen, stapeln: 25 Abenteuer aus der Welt des Bauens.", "#Baustelle"),
 17: ("2027-04-18", "Umwelt-Tage", "25 Ideen, den Planeten zu schützen", 5, "Umweltschutz für Kinder erklärt: 25 Ideen ab 5 Jahren", "Was können wir selbst tun? 25 Umwelt-Tage mit kleinen Aufgaben für die ganze Familie.", "#Umweltschutz"),
 8: ("2027-04-24", "Baufahrzeuge", "25 Tage mit Bagger, Kran und Co.", 4, "Bagger und Baufahrzeuge: 25 Ideen für Kinder ab 4", "Für Kinder, die bei jedem Bagger stehen bleiben: 25 Tage rund um starke Maschinen.", "#Bagger"),
 9: ("2027-04-28", "Berufe", "25 Berufe zum Ausprobieren", 4, "Berufe kennenlernen für Kinder: 25 Ideen ab 4 Jahren", "Was macht man da eigentlich den ganzen Tag? 25 Berufe zum Fragen und Ausprobieren.", "#Berufe"),
 3: ("2027-05-05", "Wir machen Sport", "25 Bewegungsabenteuer für die Familie", 4, "Bewegungsspiele für Kinder: 25 Ideen für die Familie", "25 Bewegungsabenteuer, am besten mit der ganzen Familie.", "#BewegungMitKindern"),
 24: ("2027-05-12", "Gesundheits-Tage", "25 Ideen für ein gesundes Familienleben", 5, "Gesund leben mit Kindern: 25 Ideen für den Alltag", "Essen, schlafen, bewegen, ausruhen: 25 Tage rund um ein gesundes Familienleben.", "#GesundeFamilie"),
 2: ("2027-05-19", "Fossilien-Tage", "25 Dino-Ausgrabungen für Kinder", 4, "Dinosaurier für Kinder ab 4: 25 Ausgrabungs-Ideen", "Ausgraben, vergleichen, staunen: 25 Tage für kleine Dino-Fans.", "#Dinosaurier"),
 20: ("2027-05-26", "Mittelalter-Tage", "So lebten die Menschen wirklich", 5, "Mittelalter für Kinder: 25 Ideen zum Alltag von damals", "Kein Ritterfilm, sondern Alltag: Wie haben die Menschen im Mittelalter gegessen, gearbeitet und gewohnt?", "#Mittelalter"),
 12: ("2027-06-02", "Roboter-Tage", "25 Abenteuer aus der Zukunft", 6, "Roboter für Kinder erklärt: 25 Ideen ab 6 Jahren", "Wie funktioniert ein Roboter? 25 Zukunfts-Abenteuer für neugierige Kinder.", "#Roboter"),
 14: ("2027-06-09", "Technik-Tage", "25-mal herausfinden, wie etwas funktioniert", 5, "Technik für Kinder: 25 Ideen, wie alles funktioniert", "„Wie geht das eigentlich?“ – 25 Technik-Tage für Kinder, die alles wissen wollen.", "#TechnikFürKinder"),
 13: ("2027-06-16", "Erfinder-Tage", "25 Tage für eigene Ideen", 5, "Erfinden mit Kindern: 25 Tage für eigene Ideen", "Von der Idee zum eigenen Bau: 25 Tage für kleine Erfinder:innen.", "#Erfinder"),
 18: ("2027-06-23", "Schatzsuche-Tage", "25 Schnitzeljagden und Rätsel", 5, "Schatzsuche für Kinder: 25 Schnitzeljagden und Rätsel", "Verstecken, Hinweise schreiben, suchen: 25 Schatzsuchen für drinnen und draußen.", "#Schatzsuche"),
 11: ("2027-07-07", "Astronauten-Tage", "25 Tage Astronautentraining", 6, "Astronaut werden: 25 Ideen für Kinder ab 6 Jahren", "Parcours bauen wie im Training und dabei lernen, was im All anders ist.", "#Astronaut"),
 10: ("2027-07-20", "Weltraum-Tage", "25 Abenteuer rund ums Universum", 6, "Weltraum für Kinder ab 6: 25 Abenteuer und Ideen", "Planeten, Sterne und viele Fragen: 25 Weltraum-Abenteuer für zu Hause.", "#Weltraum"),
 27: ("2027-08-05", "Nachthimmel-Tage", "25 Abenteuer unter Sternen", 6, "Sterne beobachten mit Kindern: 25 Ideen ab 6 Jahren", "Wenn es dunkel wird, geht es los: 25 Abenteuer unter Sternen. Passt gut zu warmen Sommernächten.", "#Sterne"),
}


# Reihe „Mein Ausmalbuch“ (29.12.2026). Ziel immer lernolotl.de/buecher/ausmalbuecher/#band
A, AB, BILD = "https://www.lernolotl.de/buecher/ausmalbuecher/", "bilder/buecher/ausmalbuecher/", "bilderbuecher-gefuehle-familienalltag"
AT = " Gedrucktes Buch bei Amazon, auf der Seite gibt es ein Ausmalbild kostenlos als PDF."
HK, HI = "#Ausmalbuch #Kita #Kitastart #Ausmalbilder #Lernolotl", "#Ausmalbuch #GefühleKinder #Ausmalbilder #Kita #Lernolotl"
FUESSE["ausmal"] = {"spruch": ["Malen, vorlesen,", "erzählen."], "zeile": "48 Bilder · 48 Sätze · 48 Fragen", "adresse": "lernolotl.de/buecher", "figur": "lernolotl-happy.png"}
AUSMAL = [
 dict(id="BU82", datum="2027-01-13", art="cover", feed=BILD, kopf="Ausmalbuch: Lernolotl in der Kita", unter="mit Fragen, die Kinder ins Erzählen bringen", bild=AB + "kita.webp", abzeichen="ab 3 Jahren", chips=["48 Bilder", "Satz zum Vorlesen", "Frage zum Erzählen"],
      titel="Ausmalbuch Kita ab 3 Jahren – malen, vorlesen, erzählen", beschreibung="Morgenkreis, Bauecke, Spielplatz, Laternenfest: ein Kita-Tag zum Ausmalen. Zu jedem Bild gibt es einen kurzen Satz und eine Frage, zum Beispiel: Wer begrüßt dich in deiner Kita?" + AT, hashtags=HK, link=A + "#kita"),
 dict(id="BU83", datum="2027-01-22", art="cover", feed=BILD, kopf="Ausmalbuch über Gefühle", unter="Lernolotl – Ich bin ich", bild=AB + "ich-bin-ich.webp", abzeichen="ab 3 Jahren", chips=["48 Bilder", "Freude, Wut, Angst, Mut", "mit Fragen"],
      titel="Ausmalbuch Gefühle ab 3 Jahren: Freude, Wut, Angst und Mut", beschreibung="Zu jedem Gefühl ein großes Bild zum Ausmalen, ein kurzer Satz zum Vorlesen und eine Frage: Was macht dich wütend? Worauf bist du stolz? Dazu kleine Ideen, was in dem Moment hilft." + AT, hashtags=HI, link=A + "#ich-bin-ich"),
 dict(id="BU84", datum="2027-02-10", art="cover", feed=BILD, kopf="Kostenloses Ausmalbild: langsam auspusten", unter="für Momente, in denen die Wut groß ist", bild=Q + "ausmal-ich-bin-ich-probe.webp", abzeichen="kostenlos", chips=["PDF zum Ausdrucken", "ohne Anmeldung", "ab 3 Jahren"],
      titel="Ausmalbild Gefühle kostenlos: tief einatmen, langsam auspusten", beschreibung="Kannst du fünf Kerzen auspusten wie Lernolotl? Ein Ausmalbild zum Ausdrucken, das ihr gleich ausprobieren könnt. Kostenloses PDF ohne Anmeldung, auch für die Kita-Gruppe. Die Seite stammt aus dem Ausmalbuch „Lernolotl – Ich bin ich“.", hashtags=HI, link=A + "#probe"),
 dict(id="BU85", datum="2027-02-24", art="einblick", feed=BILD, kopf="„Wie war’s in der Kita?“ – „Gut.“", unter="diese Fragen lassen sich leichter beantworten", seiten=[Q + "ausmal-kita-hallo.webp", Q + "ausmal-kita-auto.webp"], abzeichen="ab 3 Jahren", chips=["Bild ausmalen", "Satz vorlesen", "Frage stellen"],
      titel="Vom Kita-Tag erzählen: Ausmalbilder mit Fragen ab 3 Jahren", beschreibung="Wer begrüßt dich in deiner Kita? Was könnt ihr tun, wenn zwei dasselbe wollen? Beim Ausmalen fällt vielen Kindern das Erzählen leichter. 48 Bilder rund um den Kita-Tag." + AT, hashtags=HK, link=A + "#kita"),
 dict(id="BU86", datum="2027-03-10", art="einblick", feed=BILD, kopf="Über Wut und Angst reden – mit Stiften", unter="ein Blick ins Ausmalbuch „Ich bin ich“", seiten=[Q + "ausmal-ich-wut.webp", Q + "ausmal-ich-angst.webp"], abzeichen="ab 3 Jahren", chips=["Bild ausmalen", "Satz vorlesen", "Frage stellen"],
      titel="Mit Kindern über Wut und Angst reden: Ausmalbilder mit Fragen", beschreibung="„Mein Turm ist umgefallen! Ich bin wütend!“ Dein Kind malt, du liest vor und fragst nach. Danach pustet Lernolotl langsam aus und baut neu." + AT, hashtags=HI, link=A + "#ich-bin-ich"),
 dict(id="BU87", datum="2027-05-15", art="themen", feed=BILD, kopf="Gefühle benennen: Sätze für Kinder ab 3", unter="zum Vorlesen und Ausmalen", bild=AB + "ich-bin-ich.webp", abzeichen="ab 3 Jahren", chips=["48 Bilder", "großes A4-Format", "mit Fragen"], vorspann="Das kann dein Kind selbst sagen:", hinweis="Zu jedem Satz: ein Ausmalbild + eine Frage",
      themen=["Ich bin wütend!", "Stopp! Das möchte ich nicht.", "Kannst du mir helfen?", "Ich bin stolz auf mich!"], titel="Gefühle benennen lernen: einfache Sätze für Kinder ab 3 Jahren", beschreibung="Kurze Sätze, die Kinder im Alltag selbst benutzen können, wenn sie wütend sind, Hilfe brauchen oder Stopp sagen wollen. Im Ausmalbuch „Lernolotl – Ich bin ich“ gehört zu jedem Satz ein Bild." + AT, hashtags=HI, link=A + "#ich-bin-ich"),
 dict(id="BU88", datum="2027-06-30", art="cover", feed=BILD, kopf="Kostenloses Ausmalbild zum Kita-Start", unter="Guten Morgen! Lernolotl kommt in der Kita an", bild=Q + "ausmal-kita-probe.webp", abzeichen="kostenlos", chips=["PDF zum Ausdrucken", "ohne Anmeldung", "ab 3 Jahren"],
      titel="Ausmalbild Kita-Start kostenlos ausdrucken (PDF)", beschreibung="Wem winkst du morgens zum Abschied? Ein Ausmalbild für die Tage vor dem Kita-Start, mit einem Satz zum Vorlesen und einer Frage. Kostenloses PDF ohne Anmeldung, auch für die Kita-Gruppe. Die Seite stammt aus dem Ausmalbuch „Lernolotl in der Kita“.", hashtags=HK, link=A + "#probe"),
 dict(id="BU89", datum="2027-07-14", art="themen", feed=BILD, kopf="Bald in die Kita? Das passiert dort", unter="in Ruhe anschauen, bevor es losgeht", bild=AB + "kita.webp", abzeichen="Kita-Start", chips=["48 Bilder", "großes A4-Format", "mit Fragen"], vorspann="Das malt ihr zusammen aus:", hinweis="Zu jedem Bild: ein Satz + eine Frage",
      themen=["Ankommen und Garderobe", "Morgenkreis", "Spielen und Frühstücken", "Abgeholt werden"], titel="Kita-Eingewöhnung vorbereiten: den Kita-Tag ausmalen", beschreibung="Was passiert in der Kita eigentlich den ganzen Tag? Vor der Eingewöhnung könnt ihr euch den Ablauf Bild für Bild anschauen, ausmalen und darüber reden. Kleines Geschenk zum Kita-Start." + AT, hashtags=HK, link=A + "#kita"),
]
for _p in AUSMAL:
    _p.update(fuss="ausmal", fuer="für Eltern", marke="Lernolotl Ausmalbuch")


def liste():
    aus = [dict(p) for p in AUSMAL]
    for (nr, datum, art, feed, kopf, unter, bilder, abz, chips, themen, titel, text, tags, seite, fuer) in SCHULE:
        aus.append(dict(id=nr, datum=datum, art=art, feed=feed, fuss="schule", fuer=fuer, marke="Lernolotl DaZ-Heft" if seite == Z2 else "Lernolotl Übungsheft", kopf=kopf, unter=unter, bild=bilder[0], seiten=bilder,
                        abzeichen=abz, chips=chips, themen=themen, titel=titel, beschreibung=text, hashtags=tags, link=HEFT + seite + "/"))
    for n, (band, (datum, kopf, unter, alter, titel, text, tag)) in enumerate(ENTDECKER.items()):
        aus.append(dict(id=f"BU{55 + n}", datum=datum, art="cover", feed=TIPPS, fuss="entdecker", fuer="für Familien", marke=f"Die kleinen Entdecker · Band {band}", kopf=kopf, unter=unter,
                        bild=f"{Q}entdecker-{band:02d}.webp", abzeichen=f"ab {alter} Jahren", chips=["25 Tage", "jeden Tag ein Abenteuer", "mit Forscher-Tagebuch"], titel=titel,
                        beschreibung=text + " Jeder Tag hat denselben Aufbau: Auftrag, Wissen, Aufgabe mit Varianten, eigenes Tagebuch. Gedrucktes Buch bei Amazon, einen ganzen Tag könnt ihr auf der Buchseite lesen.",
                        hashtags=f"{tag} #Beschäftigungsideen #KinderBeschäftigen #Familienzeit #Lernolotl", link="https://www.lernolotl.de/buecher/die-kleinen-entdecker/"))
    return aus


def main():
    plan = json.load(open("pins/plan.json", encoding="utf-8"))
    namen = {p["feed"]: p["pinnwand"] for p in plan["pins"]}
    alt = {p["id"]: p["datum"] for p in plan["pins"]}
    meine = {p["id"] for p in liste()}
    rest = [p for p in plan["pins"] if p["id"] not in meine]
    am_tag = collections.Counter(p["datum"] for p in plan["pins"])
    buchtage = {p["datum"] for p in plan["pins"] if p["id"].startswith("BU")}
    neu = []
    for p in liste():
        assert len(p["titel"]) <= 100 and len(p["beschreibung"]) + 2 + len(p["hashtags"]) <= 500, (p["id"], len(p["beschreibung"]) + len(p["hashtags"]))
        tag = dt.date.fromisoformat(alt.get(p["id"], p["datum"]))
        while p["id"] not in alt and (am_tag[tag.isoformat()] >= MAX_AM_TAG or tag.isoformat() in buchtage):
            tag += dt.timedelta(days=1)
        d = tag.isoformat(); am_tag[d] += p["id"] not in alt; buchtage.add(d)
        pfad = f"pins/bilder/{p['id']}.jpg"
        bp.pin_bauen(p, FUESSE, os.getcwd()).save(pfad, "JPEG", quality=84, progressive=True)
        neu.append({"id": p["id"], "gruppe": "buecher", "pinnwand": namen[p["feed"]], "feed": p["feed"], "titel": p["titel"], "beschreibung": p["beschreibung"], "hashtags": p["hashtags"],
                    "link": p["link"], "bild": pfad, "datum": d, "nur_wenn_online": True})
        print(d, p["id"], p["titel"])
    plan["pins"] = rest + neu
    with open("pins/plan.json", "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neu)} Pins; insgesamt {len(plan['pins'])}. Hoechstens am Tag: {max(am_tag[x['datum']] for x in neu)}")


if __name__ == "__main__":
    main()
