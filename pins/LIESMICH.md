# Pin-Autopilot (Pinterest)

- `plan.json` – alle Pins mit Text, Link, Pinnwand und Datum. Datum ändern = Pin verschieben. Neue Pins hinten anhängen.
- `bilder/` – die Pin-Bilder (JPG, 1000 × 1500).
- `feed-<pinnwand>.xml` – eine Liste pro Pinnwand. Wird jeden Morgen von der GitHub Action „Pin-Autopilot“ neu geschrieben
  (`scripts/pin_feed.py`): Darin stehen alle Pins, deren Datum heute oder früher ist.
- Pinterest: Einstellungen → Inhalte importieren / Auto-Veröffentlichen → Feed-Adresse
  `https://www.lernolotl.de/pins/feed-<pinnwand>.xml` eintragen und die passende Pinnwand wählen.
- Die Pins verlinken auf creator.lernolotl.de – diese Adresse muss bei Pinterest ebenfalls bestätigt sein.

## Buch-Pins (IDs BU..)

- `buch_pins.json` – Texte und Bilder der Buch-Pins (nur Bücher, die schon bei Amazon erschienen sind).
- `scripts/buch_pins.py` baut daraus die Bilder in `bilder/` und trägt die Pins hinten in `plan.json` ein
  (gleiche ID = wird ersetzt). Danach gibt der Pin-Autopilot sie am eingetragenen Datum frei.
- Schulhefte verlinken auf creator.lernolotl.de/uebungshefte/…, Bilderbücher auf lernolotl.de/buecher/….
- Dafür gibt es eine 22. Pinnwand: „Bilderbücher über Gefühle und Familienalltag“
  → Feed `https://www.lernolotl.de/pins/feed-bilderbuecher-gefuehle-familienalltag.xml`.

## Neues Buch erschienen (seit 29.12.2026)

- `scripts/neuerscheinungen_pins.py` enthält Texte und Wunschtermine: Schulhefte je 3 Pins (Cover, Blick ins Heft, Themen),
  „Die kleinen Entdecker“ je Band 1 Pin (BU55–BU81). Neues Heft: Block in `SCHULE` anhängen, nächste freie BU-Nummer (zuletzt BU81), Bilder nach `quellen/buecher/`.
- Das Skript sucht selbst einen Tag mit höchstens 7 Pins und ohne anderen Buch-Pin. Schon eingeplante Pins behalten ihr Datum.
- Der ganze Ablauf (Websites, Creator, Pins, Reels) steht auf Pauls PC in `Aufgabengeneratoren/ABLAUF_Buch_erschienen.md`.

## Aufräumen (damit die Website nicht vollläuft)

- Jeden Morgen löscht `scripts/pin_aufraeumen.py` die Bilder aller Pins, deren Datum mehr als 30 Tage zurückliegt.
  Pinterest hat sie dann längst übernommen und speichert die Bilder selbst – die Pins bei Pinterest bleiben.
- Der Text dieser Pins wandert aus `plan.json` nach `erledigt.json` (Nachweis, was wann gepinnt wurde).
- Pro Pinnwand bleibt immer der neueste Pin stehen, damit keine Liste leer wird.
- Frist ändern: `FRIST_TAGE` oben in `scripts/pin_aufraeumen.py`.
- `quellen/` – große Cover (aus den KDP-Cover-PDFs), aus denen die Buch-Pins gebaut werden. Werden nicht automatisch gelöscht.

## Geschichten-Pins (IDs GE..), seit 22.12.2026

- `geschichten_pins.json` – 50 Pins für die Vorlesegeschichten, Gute-Nacht-Geschichten, Märchen, Tiergeschichten,
  Lernolotls Welt, Fortsetzungsgeschichten und Lernolotls Teich – 174 Pins (GE01–GE174), ein Pin pro Tag vom 23.12.2026 bis 14.06.2027 (ab GE101 automatisch: restliche Geschichten aus Lernolotls Welt und alle Folgen der Fortsetzungsgeschichten).
- `scripts/geschichten_pins_daten.py` erzeugt die Liste (Auswahl, Texte, Fragen). `scripts/geschichten_pins.py` baut daraus die Bilder in `bilder/` (Bild aus der Geschichte + Frage „Danach gemeinsam reden“)
  und trägt die Pins in `plan.json` ein (gleiche ID = wird ersetzt).
- Alle GE-Pins laufen über die vorhandene Pinnwand „Bilderbücher über Gefühle und Familienalltag“ – bei Pinterest ist nichts neu einzurichten.
- Verlängern: neue Einträge (GE51 …) mit späterem Datum in `geschichten_pins.json` ergänzen und das Skript erneut starten.

## Creator-Pins (IDs CR..), seit 22.12.2026

- `creator_pins.json` – 316 Pins für creator.lernolotl.de, vor allem für Eltern: Themenseiten Mathe/Deutsch/Englisch
  (Blatt + Lösung), Vorschule (je 2 Pins pro Seite), „Was lernt mein Kind?“ und Elternratgeber, Sachunterricht,
  Elterninfos, Klassenmaskottchen, Seiten für Lehrkräfte/Fachkräfte. Ein Pin pro Tag vom 24.12.2026 bis 08.11.2027,
  dazu Feste und Jahreszeiten jeweils einige Wochen vor der Saison. Vorschule und Elternseiten kommen zuerst.
- `scripts/creator_pins.py` baut alles neu. Braucht den Ordner `material` des Creator-Projekts
  (`LERNOLOTL_MATERIAL=…/Aufgabengeneratoren/material`), nicht im Repository.
- Alle CR-Pins laufen über vorhandene Pinnwände – bei Pinterest ist nichts neu einzurichten.
- Übungshefte, Sport, Zeugnis, Klassenplaner und DaZ sind bewusst nicht dabei (eigene Pins vorhanden bzw. Bücher erst nach Erscheinen).

## Lernstands-Pins (IDs LS..), seit 23.12.2026

- 34 Pins für die Seite „Wo steht mein Kind?“ (creator.lernolotl.de/fuer/eltern/lernstand-testen/), 26.12.2026 bis 14.09.2027.
- Dicht rund um die Halbjahreszeugnisse (29.01. viele Länder, 08.–12.02. Grundschulen NRW, 19.02. Bayern), dann Oster-, Sommerferien, Schulstart.
- `scripts/lernstand_pins.py` enthält Texte und Zeitplan und baut die Bilder (braucht Playwright); Aufgaben-Bilder: `quellen/lernstand/`.
- `"nur_wenn_online": true` in `plan.json`: Der Pin wartet, solange die Zielseite „nicht gefunden“ meldet.
- Sechs vorhandene Pinnwände – bei Pinterest ist nichts neu einzurichten.

## Ausgewählte Pins (IDs SU.., TR.., BU39–BU42), seit 23.12.2026

- `scripts/auswahl_pins.py` (Texte, Zeitplan, Bilder; Quellen in `quellen/auswahl/`): 16 ausgesuchte Sachthemen mit Kinderfrage,
  9 Pins zu Themenreihen (Themen verbinden), 4 Pins zu den Büchern „mit klarer Struktur“ (Mathe 1, Lesen und Schreiben 1).
- Bewusst nur eine Auswahl, zur passenden Jahreszeit – nicht alle Sachthemen einzeln pinnen.

## Ausmalbuch-Pins (BU82–BU89), seit 29.12.2026

- 8 Pins für lernolotl.de/buecher/ausmalbuecher/ (17.01. bis 14.07.2027), je Band Cover, Blick ins Buch, kostenloses Ausmalbild, Themen.
- `scripts/neuerscheinungen_pins.py`, Block `AUSMAL`; Bilder `quellen/buecher/ausmal-*.webp`. Kita-Start liegt bewusst im Juni/Juli.
- Unter passenden Geschichten steht eine kleine Box: `scripts/book-config.json` → `ausmalbuecher`, danach `python3 scripts/inject_book_links.py`.

## Lobkärtchen-Pins (IDs LK..), seit 26.12.2026

- 26 Pins für creator.lernolotl.de/lobkarten/ (Übersicht und 13 Seiten), 08.01. bis 20.10.2027, nach Anlass verteilt.
- `scripts/lobkarten_pins.py` (Texte, Zeitplan, Bilder; Quellen in `quellen/lobkarten/`). Alle mit `"nur_wenn_online": true`.
- Fünf vorhandene Pinnwände – bei Pinterest ist nichts neu einzurichten.

## Achtung

- `scripts/creator_pins.py` nicht einfach neu starten: Es vergibt die CR-Nummern neu, schon gezeigte Pins kämen doppelt.
  Neue Creator-Seiten lieber als eigene kleine Gruppe anhängen (wie LS).

## Erinnerung

- Eine geplante Aufgabe prüft jeden Montag `plan.json` und meldet sich nur, wenn eine Gruppe in den nächsten 10 Tagen endet.
