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

## Aufräumen (damit die Website nicht vollläuft)

- Jeden Morgen löscht `scripts/pin_aufraeumen.py` die Bilder aller Pins, deren Datum mehr als 30 Tage zurückliegt.
  Pinterest hat sie dann längst übernommen und speichert die Bilder selbst – die Pins bei Pinterest bleiben.
- Der Text dieser Pins wandert aus `plan.json` nach `erledigt.json` (Nachweis, was wann gepinnt wurde).
- Pro Pinnwand bleibt immer der neueste Pin stehen, damit keine Liste leer wird.
- Frist ändern: `FRIST_TAGE` oben in `scripts/pin_aufraeumen.py`.
- `quellen/` – große Cover (aus den KDP-Cover-PDFs), aus denen die Buch-Pins gebaut werden. Werden nicht automatisch gelöscht.

## Geschichten-Pins (IDs GE..), seit 22.12.2026

- `geschichten_pins.json` – 50 Pins für die Vorlesegeschichten, Gute-Nacht-Geschichten, Märchen, Tiergeschichten,
  Lernolotls Welt, Fortsetzungsgeschichten und Lernolotls Teich – seit 22.12.2026 100 Pins (GE01–GE100), ein Pin pro Tag vom 23.12.2026 bis 01.04.2027.
- `scripts/geschichten_pins_daten.py` erzeugt die Liste (Auswahl, Texte, Fragen). `scripts/geschichten_pins.py` baut daraus die Bilder in `bilder/` (Bild aus der Geschichte + Frage „Danach gemeinsam reden“)
  und trägt die Pins in `plan.json` ein (gleiche ID = wird ersetzt).
- Alle GE-Pins laufen über die vorhandene Pinnwand „Bilderbücher über Gefühle und Familienalltag“ – bei Pinterest ist nichts neu einzurichten.
- Verlängern: neue Einträge (GE51 …) mit späterem Datum in `geschichten_pins.json` ergänzen und das Skript erneut starten.
