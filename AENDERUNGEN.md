# Bücher „mit klarer Struktur“ verlinkt — 14.12.2026

- Erschienen: „Mathe Klasse 1 mit klarer Struktur“ (B0HW28XZ86) und „Lesen und Schreiben Klasse 1 mit klarer Struktur“ (B0HW21HDR2).
- `buecher/index.html`: neuer Abschnitt `#klare-struktur` (Cover in `bilder/buecher/klare-struktur/`, Amazon, Leseprobe im Creator, reizarme Blätter).
- `bibliothek/produkte.json`: kdp-055 / kdp-056 (Themen schule-lernen + autismus-adhs; Bilder `bilder/produkte/kdp-055.jpg`, `kdp-056.jpg`) – Bibliothek-Seiten baut der Workflow.
- `index.html`: Eltern-Kasten verlinkt die Reihe.

# GEO – Optimierung für KI-Suchen (Gemini, ChatGPT, Perplexity) — 12.12.2026

- Neu `scripts/geo_optimieren.py` + Workflow `.github/workflows/geo.yml` (läuft nach jedem Push automatisch):
  jede Seite bekommt einen Marken-Steckbrief (JSON-LD `data-geo="lernolotl"`: Organisation „Der Lernolotl“, verknüpft mit
  creator.lernolotl.de, Website, Seite mit Beschreibung, Bild und Datum der letzten echten Änderung). Der alte Startseiten-Block
  mit einer Person als Herausgeber wird dabei ersetzt.
- `llms.txt` wird jetzt automatisch gebaut: Kopf aus `scripts/llms_kopf.md` (von Hand pflegen, NICHT mehr llms.txt direkt)
  + alle Seiten mit Titel und Beschreibung. Neu im Kopf: „Antworten auf häufige Fragen von Eltern“.
- `robots.txt`: KI-Suchen (Google-Extended, OAI-SearchBot, GPTBot, PerplexityBot, ClaudeBot u. a.) ausdrücklich erlaubt.

# Klickzählung mit GoatCounter — 11.12.2026

- `cookies.js`: zählt jetzt zusätzlich anonym, **welcher** Link oder Knopf angeklickt wird (GoatCounter-Ereignis „klick:<Ziel>“,
  z. B. `klick:creator.lernolotl.de/fuer/vorschule/` oder `klick:amazon.de/dp/…`). Ohne Eingaben, ohne `?…`-Zusätze, ohne
  E-Mail-Adressen/Telefonnummern; nicht in den Lernspielen (/spiele/).
- Zähler jetzt auch auf `datenschutz.html`, `impressum.html`, `kontakt.html`, `cookie-richtlinie.html`, `lernolotl/kontakt.html`
  (die übrigen Seiten ohne `cookies.js` sind nur Weiterleitungen).
- `datenschutz.html` (Abschnitt 4) und `cookie-richtlinie.html` (3.2): Klickzählung beschrieben, Stand Dezember 2026.
- Gleiches auf creator.lernolotl.de (`Landingpage/zaehler.js`, Präfix „creator-klick:“).

# Elternbereich, Übungshefte „einfach erklärt“, Kontaktdaten — 26.11.2026

Dateien zum Drüberkopieren und Committen (GitHub: „Add file → Upload files“, Ordner einfach hineinziehen):

- `index.html`: neuer Kasten **„Für Eltern“** direkt unter dem Kopfbereich (Elternbereich im Creator, Mein Lernzimmer,
  Hilfen für Zuhause, Übungshefte), Menüpunkt „Für Eltern“; alle Hinweise auf die „Testphase“ entfernt; Fußzeile mit Link
  zu den Übungsheften.
- `buecher/einfach-erklaert/index.html` (neu): Reihenseite „Lernolotl – einfach erklärt“ mit Vorteilen, allen erschienenen
  Heften (Mathe 1–4, Deutsch 1–2) und „Demnächst“ (Deutsch 3–4, Englisch 3–4).
- `buecher/mathe-einfach-erklaert/index.html` (neu): leitet den alten Link (…#klasse-N) auf die neue Seite um.
- `buecher/index.html`: neuer Abschnitt mit den Übungsheften.
- `bibliothek/produkte.json`: kdp-049 bis kdp-054 (Thema „Schule & Lernen“); die Themenseiten baut der Workflow
  „Bibliothek-Themenseiten neu bauen“ selbst nach (liegen hier aber schon fertig bei).
- Bilder: `bilder/buecher/einfach-erklaert/*.webp` (Cover), `bilder/produkte/kdp-049.jpg` … `kdp-054.jpg`.
- Kontakt: E-Mail überall `kontakt@lernolotl.de` (Datenschutz, Cookie-Richtlinie, Lernolotl-Kontakt); Telefon im Impressum
  (zweiter schneller Kontaktweg nach § 5 DDG).

# Etsy-Abgleich: gelöschte Listings automatisch entfernen — November 2026

Dateien zum Drüberkopieren und Committen:

- `scripts/etsy_aufraeumen.py` (neu): gleicht die Etsy-CSV mit allen bekannten Listings ab. Was nicht mehr im Shop ist,
  fliegt aus `bibliothek/produkte.json` (samt Produktbild), aus `lernolotl/ratgeber.js` und als Link aus allen Seiten.
  Leere Kästen (Lernmaterialien inkl. „oder noch besser“-Trenner, Bundle, Sticky-Leiste, Ratgeber-Box, Vorlesekarten-Tipp)
  verschwinden mit. Sicherheitsbremse: bricht ab, wenn mehr als 50 % auf einmal weg wären.
  Dasselbe Skript liegt auch in autismus-adhs-erfahrungswissen und autism-adhd-family.
- `etsy-abgleich.json` (neu): Einstellungen des Skripts für dieses Repo.
- `bibliothek/etsy-zuordnung.json` (neu): Listing-Nummer ↔ Titel + Bildnummern. Wird bei jedem Lauf nachgeführt.
  Umbenannte Listings werden über ihre Bilder wiedererkannt.
- `.github/workflows/etsy-bilder.yml`: läuft wie bisher beim Hochladen von `bibliothek/etsy-listings.csv`,
  räumt jetzt aber zuerst auf und baut am Ende die Bibliothek-Themenseiten neu. Von Hand: „Nur prüfen“ zeigt nur an.
- Bericht jedes Laufs: `_werkstatt/etsy-abgleich-bericht.md` und in der Actions-Zusammenfassung.

---

# Rechtliche Korrekturen lernolotl.de — November 2026

5 geänderte Dateien, zum Drüberkopieren und Committen. Kein Rechtsrat – vor dem Start prüfen lassen.

- `impressum.html`: Satz „Dieses Impressum gilt auch für den Lernolotl Creator unter creator.lernolotl.de“; Google AdSense aus der Liste der Werbepartner entfernt (nicht eingebunden).
- `datenschutz.html`: GitHub verarbeitet die IP-Adresse (nicht „anonymisiert“) + Grundlage der USA-Übermittlung ([PRÜFEN] im Quelltext);
  Abschnitt 10 ohne „Marketing-Cookies: AdSense“, jetzt „Cookies und Speicher im Browser“; neuer Abschnitt 10a „Lernolotl Creator“; Stand November 2026.
- `cookie-richtlinie.html`: „Statistik (ohne Cookies)“, `cookieConsent` ist Local Storage, Banner-Abschnitt = Hinweis, AdSense-Reste raus, Abschnitt 7a Creator.
- `cookies.js`: Der Banner ist jetzt ein ehrlicher Hinweis mit „Verstanden“ (keine Scheinauswahl). Text zentral im Skript, alle Seiten bleiben unverändert.
- `index.html`: normaler Link „Arbeitsblätter erstellen (Creator)“ in der Kopfzeile und im Fuß (kein iframe). Die schöne Kachel kommt später.

---

# Rechtliche Korrekturen lernolotl.de — September 2026

117 geänderte Dateien. Alle Pfade entsprechen der Repo-Struktur:
einfach über den bestehenden Stand kopieren und committen.

Kein Rechtsrat. Die Punkte stammen aus einem Abgleich des Repo-Stands
mit dem, was auf der Seite tatsächlich läuft.

---

## 1. OS-Plattform entfernt (Abmahnrisiko)
`impressum.html`, `lernolotl/impressum.html`

Die EU-Plattform zur Online-Streitbeilegung wurde zum 20. Juli 2025
eingestellt (Verordnung EU 2024/3228). Seitdem ist der Hinweis nicht
nur überflüssig, sondern muss entfernt werden — ein verbliebener Link
gilt als abmahnfähig.

Ersetzt durch die weiterhin bestehende Pflichtangabe nach § 36 VSBG.

## 2. Google AdSense: Code und Erklärungen entfernt
`cookies.js`, `datenschutz.html`, `cookie-richtlinie.html` (+ lernolotl/)

Der AdSense-Loader stand mit unausgefüllter Platzhalter-ID
(`ca-pub-XXXXXXXXXXXXXXX`) im Code und wurde bei Klick auf
„Alle akzeptieren" geladen. Gleichzeitig erklärten Datenschutz- und
Cookie-Seite AdSense als aktiv eingesetzt.

Beides passte nicht zusammen und nicht zur Realität. Der Loader ist
raus, die Erklärungen sagen jetzt, dass derzeit kein Werbenetzwerk
eingebunden ist. An der Stelle in `cookies.js` steht ein Kommentar,
wo der Aufruf hingehört, falls du AdSense später wirklich nutzt.

## 3. Google Analytics: falsche Cookie-Angaben entfernt
`cookie-richtlinie.html` (+ lernolotl/)

Die Cookie-Tabelle führte `_ga`, `_gid`, `IDE`, `DSID` und `NID` auf.
Keines dieser Cookies wird gesetzt — Google Analytics läuft auf der
Seite nicht. Eine Cookie-Richtlinie, die Dienste auflistet, die es
nicht gibt, ist genauso fehlerhaft wie eine, die welche verschweigt.

## 4. Cookie-Banner-Text korrigiert (110 Seiten)
Der Banner behauptete, die Seite zeige „personalisierte Werbung"
bzw. „relevante Anzeigen". Das stimmte nicht. Neuer Text benennt,
was tatsächlich passiert: anonyme, cookiefreie Reichweitenmessung,
keine Werbe- oder Tracking-Cookies.

## 5. GoatCounter: Begründung richtiggestellt
`cookies.js`

Im Code stand „technisch notwendig". Reichweitenmessung ist nie
technisch notwendig — mit dieser Begründung wäre sie angreifbar.
GoatCounter setzt allerdings keine Cookies und speichert nichts auf
dem Endgerät, sodass § 25 Abs. 1 TDDDG nicht greift und
Art. 6 Abs. 1 lit. f DSGVO trägt. Genau das steht jetzt dort.

## 6. Werbekennzeichnung ergänzt
`cookies.js`

Die per JavaScript eingefügten Produktboxen (Vorlesezeit-Karten,
Gefühls-Bundles) waren nicht als Werbung erkennbar. Labels tragen
jetzt „Anzeige · …", und alle Produktlinks haben `rel="sponsored"`.

## 7. Preisangabe aus dem Button entfernt
`cookies.js`

Im Button stand „3,99 € · Jetzt holen". Preise auf der eigenen Seite
musst du aktuell halten und geraten in die Nähe von
Preisangabenpflichten. Jetzt: „Auf Etsy ansehen" — der Preis steht
dort, wo er ohnehin gepflegt wird.

## 8. Weiterleitungen zu Amazon und Etsy erklärt
`datenschutz.html` (+ lernolotl/)

Neuer Abschnitt 5a: reine Textlinks, keine eingebetteten Skripte
oder Zählpixel, Verarbeitung erst ab Klick, mit Verweis auf die
Datenschutzerklärungen beider Anbieter.

## 9. Stand-Datum aktualisiert
Datenschutz und Cookie-Richtlinie standen auf „Januar 2025".

---

## Noch offen — bitte selbst prüfen

- **Amazon-Partner-ID `prawe-21`:** Im Impressum genannt, aber die
  Buchlinks im Repo enthalten keinen `tag=`-Parameter. Entweder die
  Links ergänzen oder die Teilnahme im Impressum streichen.
- **Autorenname:** Das Impressum nennt „Paul Rawe", die Meta-Angabe
  auf der Startseite „Paul R.". Sollte einheitlich sein.
- **Bildrechte-Absatz im Impressum** spricht von Produktbildern
  „vom Hersteller bzw. von Amazon". Wenn du nur eigene Cover
  verwendest, ist das missverständlich.
- **Barrierefreiheitsstärkungsgesetz (BFSG):** Seit Juni 2025 in
  Kraft. Da die Seite selbst nichts verkauft, spricht viel für eine
  Ausnahme — im Zweifel kurz anwaltlich klären lassen.
