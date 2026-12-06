# Pin-Autopilot (Pinterest)

- `plan.json` – alle Pins mit Text, Link, Pinnwand und Datum. Datum ändern = Pin verschieben. Neue Pins hinten anhängen.
- `bilder/` – die Pin-Bilder (JPG, 1000 × 1500).
- `feed-<pinnwand>.xml` – eine Liste pro Pinnwand. Wird jeden Morgen von der GitHub Action „Pin-Autopilot“ neu geschrieben
  (`scripts/pin_feed.py`): Darin stehen alle Pins, deren Datum heute oder früher ist.
- Pinterest: Einstellungen → Inhalte importieren / Auto-Veröffentlichen → Feed-Adresse
  `https://www.lernolotl.de/pins/feed-<pinnwand>.xml` eintragen und die passende Pinnwand wählen.
- Die Pins verlinken auf creator.lernolotl.de – diese Adresse muss bei Pinterest ebenfalls bestätigt sein.
