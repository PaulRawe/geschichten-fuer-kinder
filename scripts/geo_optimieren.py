#!/usr/bin/env python3
"""
Lernolotl – GEO (Optimierung für KI-Suchen wie Gemini, ChatGPT, Perplexity) – 12.12.2026
=========================================================================================
Läuft automatisch nach jedem Push (.github/workflows/geo.yml). Macht zwei Dinge:

1. Jede Seite bekommt einen einheitlichen Steckbrief für Maschinen (JSON-LD, Block mit data-geo="lernolotl"):
   - die Marke „Der Lernolotl“ als Organisation – verknüpft mit dem Lernolotl Creator (sameAs),
     damit KI-Suchen beide Seiten als EINE Marke erkennen
   - die Website und die Seite selbst mit Titel, Beschreibung, Bild und Datum der letzten echten Änderung
     (dateModified; Bot-Commits zählen nicht – gleiche Regel wie die Sitemap)
   Vorhandene Angaben (Bücher, Artikel …) bleiben unverändert. Der Block wird bei jedem Lauf ersetzt, nie doppelt eingefügt.
2. llms.txt wird neu gebaut: der Kopf aus scripts/llms_kopf.md (von Hand gepflegt) + automatisch alle Seiten mit Titel
   und Beschreibung. So kennt eine KI-Suche jede Geschichte und jede Bibliotheksseite, auch neue.

Öffentliche Seiten nennen keine Personen: Herausgeber ist immer die Marke („Der Lernolotl“).
"""
from __future__ import annotations

import html
import json
import re
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generate_sitemap as gs  # noqa: E402  (gleiche Seitenauswahl und Git-Daten wie die Sitemap)

REPO = gs.REPO
BASE = gs.BASE_URL
CREATOR = "https://creator.lernolotl.de"
ORG_ID = BASE + "/#organisation"
SITE_ID = BASE + "/#website"

ORG = {"@type": "Organization", "@id": ORG_ID, "name": "Der Lernolotl", "alternateName": ["Lernolotl", "Lernolotl Creator"],
       "url": BASE + "/", "logo": {"@type": "ImageObject", "url": BASE + "/apple-touch-icon.png"},
       "description": "Der Lernolotl hilft Familien und Grundschul-Lehrkräften: kostenlose Vorlesegeschichten für Kinder von 3 bis 10 Jahren, "
                      "Bilderbücher und Übungshefte sowie der Lernolotl Creator für Arbeitsblätter der Klassen 1–4 mit Lösung.",
       "sameAs": [CREATOR + "/"], "areaServed": "DE", "knowsAbout": [
           "Vorlesegeschichten", "Gefühle bei Kindern", "Einschlafen", "Grundschule", "Lernen zu Hause", "Hausaufgaben",
           "Arbeitsblätter Klasse 1–4", "Lesen lernen", "Autismus und ADHS im Familienalltag", "Deutsch als Zweitsprache"]}
WEBSITE = {"@type": "WebSite", "@id": SITE_ID, "name": "Der Lernolotl", "url": BASE + "/", "inLanguage": "de-DE",
           "publisher": {"@id": ORG_ID}}

GEO_RE = re.compile(r'\s*<script type="application/ld\+json" data-geo="lernolotl">.*?</script>', re.S)
# alter Startseiten-Block nannte eine Person als Herausgeber – wird durch den Marken-Block ersetzt
ALT_START_RE = re.compile(r'\s*<script type="application/ld\+json">\s*\{\s*"@context": "https://schema.org",\s*"@type": "WebSite",'
                          r'(?:(?!</script>).)*?"@type": "Person"(?:(?!</script>).)*?</script>', re.S)


def meta(text: str, name: str, attr="name") -> str:
    m = re.search(rf'<meta\s+{attr}=["\']{re.escape(name)}["\']\s+content=["\']([^"\']*)["\']', text, re.I) or \
        re.search(rf'<meta\s+content=["\']([^"\']*)["\']\s+{attr}=["\']{re.escape(name)}["\']', text, re.I)
    return html.unescape(m.group(1)).strip() if m else ""


def titel(text: str) -> str:
    m = re.search(r"<title>(.*?)</title>", text, re.S | re.I)
    return re.sub(r"\s+", " ", html.unescape(m.group(1))).strip() if m else ""


def seitentyp(rel: str) -> str:
    if rel == "index.html" or rel.startswith("bibliothek/") or rel in (
            "geschichten-ueber-gefuehle.html", "gute-nacht-geschichten.html", "tiergeschichten.html", "maerchen.html",
            "abenteuergeschichten.html", "lernolotls-welt.html") or rel == "buecher/index.html":
        return "CollectionPage"
    return "WebPage"


def knoten(rel: str, text: str, datum: str | None) -> dict:
    url = gs.page_url(rel)
    seite = {"@type": seitentyp(rel), "@id": url + "#seite", "url": url, "name": titel(text) or "Der Lernolotl",
             "inLanguage": "de-DE", "isPartOf": {"@id": SITE_ID}, "publisher": {"@id": ORG_ID}}
    beschreibung = meta(text, "description") or meta(text, "og:description", "property")
    if beschreibung:
        seite["description"] = beschreibung
    bild = meta(text, "og:image", "property")
    if bild:
        seite["primaryImageOfPage"] = {"@type": "ImageObject", "url": bild if bild.startswith("http") else BASE + "/" + bild.lstrip("/")}
    if datum:
        seite["dateModified"] = datum
    if rel == "index.html":
        seite["about"] = {"@id": ORG_ID}
    return {"@context": "https://schema.org", "@graph": [ORG, WEBSITE, seite]}


def einfuegen(text: str, block: str) -> str:
    text = GEO_RE.sub("", text)
    text = ALT_START_RE.sub("", text)
    i = text.lower().find("</head>")
    if i < 0:
        return text
    return text[:i].rstrip() + "\n" + block + "\n" + text[i:]


def llms_bauen(seiten: list[tuple[str, str, str]]):
    kopf_datei = REPO / "scripts" / "llms_kopf.md"
    kopf = kopf_datei.read_text(encoding="utf-8").rstrip() if kopf_datei.exists() else "# Der Lernolotl"
    gruppen: dict[str, list[str]] = {}
    for rel, t, d in seiten:
        if rel == "index.html":
            continue
        g = ("Bibliothek nach Thema" if rel.startswith("bibliothek/") else "Bücher" if rel.startswith("buecher/")
             else "Spiele" if rel.startswith("spiele/") else "Geschichten und Seiten")
        name = re.sub(r"\s*[|–-]\s*(Der Lernolotl|Lernolotl|Gefühlsgeschichten)\s*$", "", t) or rel
        gruppen.setdefault(g, []).append(f"- [{name}]({gs.page_url(rel)})" + (f": {d}" if d else ""))
    teile = [kopf, "", f"## Alle Seiten (automatisch erstellt, Stand {date.today().isoformat()})", ""]
    for g in ("Geschichten und Seiten", "Bibliothek nach Thema", "Bücher", "Spiele"):
        if g in gruppen:
            teile += [f"### {g}", "", *sorted(gruppen[g], key=str.lower), ""]
    (REPO / "llms.txt").write_text("\n".join(teile).rstrip() + "\n", encoding="utf-8")
    print(f"llms.txt: {sum(len(v) for v in gruppen.values())} Seiten")


def main():
    daten = gs.git_dates()
    geaendert, liste = 0, []
    for rel in gs.collect_pages():
        if rel.startswith("_werkstatt/"):
            continue
        pfad = REPO / rel
        text = pfad.read_text(encoding="utf-8", errors="ignore")
        mensch, egal = daten.get(rel, (None, None))
        block = ('<script type="application/ld+json" data-geo="lernolotl">'
                 + json.dumps(knoten(rel, text, mensch or egal), ensure_ascii=False).replace("</", "<\\/") + "</script>")
        neu = einfuegen(text, block)
        if neu != text:
            pfad.write_text(neu, encoding="utf-8")
            geaendert += 1
        liste.append((rel, titel(text), meta(text, "description")))
    llms_bauen(liste)
    print(f"GEO-Steckbrief: {geaendert} Seiten aktualisiert, {len(liste)} Seiten geprüft")


if __name__ == "__main__":
    main()
