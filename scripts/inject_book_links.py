#!/usr/bin/env python3
"""
Lernolotl – Book Link Injector
================================
Liest scripts/book-config.json und:

1. Fügt auf jeder passenden lernolotls-welt-*.html Seite eine "Jetzt als Buch"-Box
   ein (zwischen <!-- LERNOLOTL-BOOK-START --> / -END --> Markern, direkt vor dem
   bestehenden "Weitere Welten"-Block bzw. vor dem Footer).
2. Tauscht auf lernolotls-welt.html die Maskottchen-Icons in den Story-Cards gegen
   die echten Buchcover aus.
3. Fügt auf lernolotls-welt.html ein kompaktes "Bücherregal" mit allen Büchern
   (inkl. Schulstarter-Heft, das keine eigene Seite hat) ein.

4. Seit 29.12.2026: Fügt unter passende Geschichten eine zweite, kleinere Box "Passend zum Ausmalen" ein
   (book-config.json → "ausmalbuecher"; Seiten nach Anfang des Dateinamens, je Anfang ein eigener Satz).

Idempotent: mehrfaches Ausführen überschreibt nur den Inhalt zwischen den Markern
bzw. lässt bereits getauschte Bilder unangetastet. Sicher als GitHub Action nutzbar.
"""

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = Path(__file__).resolve().parent / "book-config.json"

BOOK_START = "<!-- LERNOLOTL-BOOK-START -->"
BOOK_END = "<!-- LERNOLOTL-BOOK-END -->"
SHELF_START = "<!-- LERNOLOTL-BOOKSHELF-START -->"
SHELF_END = "<!-- LERNOLOTL-BOOKSHELF-END -->"

RELATED_START = "<!-- LERNOLOTL-RELATED-START -->"
AUSMAL_START = "<!-- LERNOLOTL-AUSMAL-START -->"
AUSMAL_END = "<!-- LERNOLOTL-AUSMAL-END -->"


def render_book_box(book: dict) -> str:
    return f"""{BOOK_START}
<style>
.ll-book-box{{max-width:900px;margin:0 auto 28px;padding:0;background:#fff;border-radius:24px;
box-shadow:0 12px 40px rgba(0,0,0,0.08);overflow:hidden;display:flex;align-items:center;
font-family:'Nunito','Segoe UI',Verdana,sans-serif;}}
.ll-book-cover{{flex-shrink:0;width:150px;background:#111;display:flex;align-items:center;
justify-content:center;padding:20px;}}
.ll-book-cover img{{width:100%;border-radius:6px;box-shadow:0 6px 18px rgba(0,0,0,0.35);display:block;}}
.ll-book-info{{padding:26px 30px;}}
.ll-book-label{{display:inline-block;background:#232f3e;color:#fff;font-size:.72em;font-weight:800;
text-transform:uppercase;letter-spacing:.05em;padding:5px 12px;border-radius:14px;margin-bottom:10px;}}
.ll-book-title{{font-family:'Fredoka One',cursive;font-size:1.3em;color:#232f3e;margin-bottom:6px;
line-height:1.25;}}
.ll-book-desc{{color:#555;font-size:.92em;line-height:1.5;margin-bottom:14px;max-width:520px;}}
.ll-book-btn{{display:inline-flex;align-items:center;gap:6px;background:#ff9900;color:#111;
font-weight:800;font-size:.92em;padding:10px 20px;border-radius:24px;text-decoration:none;
transition:transform .2s;}}
.ll-book-btn:hover{{transform:translateY(-2px);}}
@media (max-width:600px){{.ll-book-box{{flex-direction:column;}}.ll-book-cover{{width:100%;padding:24px;}}}}
</style>
<section class="ll-book-box">
  <div class="ll-book-cover"><img src="{book['cover']}" alt="Buchcover: {book['title']}" loading="lazy"></div>
  <div class="ll-book-info">
    <div class="ll-book-label"><img class="lz-ico" src="/bilder/lernolotl-ui/liest.webp" alt="" aria-hidden="true" width="64" height="64" loading="lazy" style="height:1.4em;width:auto;vertical-align:-0.32em;margin-right:.15em">Anzeige · Jetzt als Buch</div>
    <h3 class="ll-book-title">{book['title']}</h3>
    <p class="ll-book-desc">{book['blurb']}</p>
    <a href="{book['amazon']}" class="ll-book-btn" target="_blank" rel="noopener sponsored">Bei Amazon ansehen →</a>
  </div>
</section>
{BOOK_END}"""


def upsert_between_markers(html: str, start: str, end: str, block: str, anchor: str | None) -> str:
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.DOTALL)
    if pattern.search(html):
        return pattern.sub(block, html)
    if anchor and anchor in html:
        return html.replace(anchor, block + "\n\n" + anchor, 1)
    if "<footer>" in html:
        return html.replace("<footer>", block + "\n\n<footer>", 1)
    return html + "\n" + block


def inject_book_box(book: dict) -> bool:
    page_path = REPO_ROOT / book["page"]
    if not page_path.exists():
        print(f"  [SKIP] {book['page']} nicht gefunden")
        return False
    html = page_path.read_text(encoding="utf-8")
    new_html = upsert_between_markers(html, BOOK_START, BOOK_END, render_book_box(book), RELATED_START)
    if new_html != html:
        page_path.write_text(new_html, encoding="utf-8")
        print(f"  [OK] Buch-Box aktualisiert: {book['page']}")
        return True
    print(f"  [--] Keine Änderung: {book['page']}")
    return False


def inject_story_pages(book: dict) -> int:
    """Fügt die Buch-Box auf JEDER einzelnen Geschichtenseite der passenden Welt ein
    (z.B. sport-geschichte-1-schwimmen.html, sport-geschichte-2-verlieren.html, ...)."""
    prefix = book.get("story_prefix")
    if not prefix:
        return 0
    lernolotl_dir = REPO_ROOT / "lernolotl"
    pages = sorted(lernolotl_dir.glob(f"{prefix}*.html"))
    if not pages:
        print(f"  [WARN] Keine Geschichtenseiten für Prefix '{prefix}' gefunden")
        return 0
    changed = 0
    block = render_book_box(book)
    for page_path in pages:
        html = page_path.read_text(encoding="utf-8")
        new_html = upsert_between_markers(html, BOOK_START, BOOK_END, block, RELATED_START)
        if new_html != html:
            page_path.write_text(new_html, encoding="utf-8")
            changed += 1
    print(f"  [OK] {changed}/{len(pages)} Geschichtenseiten aktualisiert (Prefix: {prefix})")
    return changed


def render_bookshelf(books: list[dict]) -> str:
    items = []
    for b in books:
        items.append(f"""    <a href="{b['amazon']}" class="ll-shelf-item" target="_blank" rel="noopener sponsored">
      <img src="{b['cover']}" alt="Cover: {b['title']}" loading="lazy">
      <span class="ll-shelf-title">{b['title']}</span>
      <span class="ll-shelf-cta">Bei Amazon →</span>
    </a>""")
    items_html = "\n".join(items)
    return f"""{SHELF_START}
<style>
.ll-shelf-section{{background:#fff;border-radius:32px;padding:40px;box-shadow:0 12px 40px rgba(61,95,117,0.15);
margin-bottom:28px;font-family:'Nunito',sans-serif;}}
.ll-shelf-grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:16px;margin-top:24px;}}
.ll-shelf-item{{display:flex;flex-direction:column;align-items:center;text-align:center;
background:#e8f4f8;border:1.5px solid #a8c5d9;border-radius:18px;padding:16px 12px;
text-decoration:none;color:inherit;transition:all .25s;}}
.ll-shelf-item:hover{{background:#fff;border-color:#5a7d95;transform:translateY(-4px);
box-shadow:0 10px 26px rgba(90,125,149,0.2);}}
.ll-shelf-item img{{width:72px;border-radius:6px;box-shadow:0 6px 16px rgba(0,0,0,0.2);margin-bottom:10px;}}
.ll-shelf-title{{font-family:'Fredoka One',cursive;color:#3d5f75;font-size:.88em;line-height:1.25;margin-bottom:6px;}}
.ll-shelf-cta{{font-size:.75em;font-weight:800;color:#c45d00;}}
</style>
<section class="ll-shelf-section fade-in">
  <span class="section-label"><img class="lz-ico" src="/bilder/lernolotl-ui/hilft.webp" alt="" aria-hidden="true" width="64" height="64" loading="lazy" style="height:1.4em;width:auto;vertical-align:-0.32em;margin-right:.15em">Anzeige · Zum Vorlesen &amp; Behalten</span>
  <h2 class="section-title">Alle Bücher auf einen Blick</h2>
  <p class="section-intro">Die Geschichten gibt's auch gedruckt – zum Mitnehmen, Verschenken und Vorlesen ganz ohne Bildschirm.</p>
  <div class="ll-shelf-grid">
{items_html}
  </div>
</section>
{SHELF_END}"""


def update_welt_page(books: list[dict]) -> bool:
    welt_path = REPO_ROOT / "lernolotl" / "lernolotls-welt.html"
    if not welt_path.exists():
        print("  [SKIP] lernolotls-welt.html nicht gefunden")
        return False
    html = welt_path.read_text(encoding="utf-8")
    original = html

    # 1) Avatare in den Story-Cards durch echte Buchcover ersetzen
    for b in books:
        old = b.get("welt_avatar_old")
        if not old:
            continue
        if old in html:
            html = html.replace(old, b["cover"])
            print(f"  [OK] Avatar getauscht: {old} → {b['cover']}")
        elif b["cover"] not in html:
            print(f"  [WARN] Avatar '{old}' nicht gefunden (evtl. schon getauscht)")

    # Kreis-Avatare -> abgerundete Rechtecke (Buchcover statt Portraitfoto)
    html = html.replace(
        ".story-avatar {\n            width: 64px; height: 64px;\n            border-radius: 50%;",
        ".story-avatar {\n            width: 64px; height: 64px;\n            border-radius: 12px;",
    )

    # 2) Bücherregal-Sektion einfügen (vor der quicklink-row)
    shelf_block = render_bookshelf(books)
    anchor = '<div class="quicklink-row">'
    html = upsert_between_markers(html, SHELF_START, SHELF_END, shelf_block, anchor)

    if html != original:
        welt_path.write_text(html, encoding="utf-8")
        print("  [OK] lernolotls-welt.html aktualisiert")
        return True
    print("  [--] Keine Änderung: lernolotls-welt.html")
    return False


def render_ausmal_box(buch: dict, text: str) -> str:
    return f"""{AUSMAL_START}
<style>
.ll-ausmal{{max-width:900px;margin:0 auto 28px;background:#fff;border-radius:24px;box-shadow:0 12px 40px rgba(0,0,0,0.08);
display:grid;grid-template-columns:130px 1fr;gap:24px;align-items:center;padding:22px 26px;font-family:'Nunito','Segoe UI',Verdana,sans-serif;text-align:left;}}
.ll-ausmal img.cov{{width:100%;height:auto;border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,0.2);display:block;}}
.ll-ausmal .lab{{display:inline-block;background:#e8f4f8;color:#2f4657;font-size:.74em;font-weight:800;padding:5px 12px;border-radius:14px;margin-bottom:8px;}}
.ll-ausmal h3{{font-size:1.2em;color:#232f3e;margin:0 0 6px;line-height:1.3;}}
.ll-ausmal p{{color:#555;font-size:.94em;line-height:1.55;margin:0 0 14px;}}
.ll-ausmal .kn{{display:flex;flex-wrap:wrap;gap:10px;}}
.ll-ausmal .kn a{{font-weight:800;font-size:.9em;padding:10px 18px;border-radius:24px;text-decoration:none;background:#ff9900;color:#111;}}
.ll-ausmal .kn a.zwei{{background:#fff;color:#2f4657;box-shadow:inset 0 0 0 2px #a8c5d9;}}
@media (max-width:600px){{.ll-ausmal{{grid-template-columns:84px 1fr;gap:16px;padding:18px;align-items:start;}}.ll-ausmal .kn{{grid-column:1/-1;}}}}
@media print{{.ll-ausmal{{display:none;}}}}
</style>
<section class="ll-ausmal">
  <a href="/buecher/ausmalbuecher/#{buch['key']}"><img class="cov" src="{buch['cover']}" alt="Cover: {buch['title']}" width="640" height="905" loading="lazy"></a>
  <div>
    <span class="lab">Anzeige · Für Eltern: passend zum Ausmalen</span>
    <h3>{buch['title']}</h3>
    <p>{text}</p>
    <div class="kn"><a href="{buch['amazon']}" target="_blank" rel="noopener sponsored">Bei Amazon ansehen</a><a class="zwei" href="{buch['probe']}" target="_blank">1 Ausmalbild kostenlos (PDF)</a></div>
  </div>
</section>
{AUSMAL_END}"""


def inject_ausmal(buecher: list[dict]) -> int:
    geaendert = 0
    for buch in buecher:
        for anfang, text in buch["seiten"].items():
            seiten = sorted(REPO_ROOT.glob(anfang + "*.html"))
            if not seiten:
                print(f"  [WARN] Keine Seite für '{anfang}'")
            for pfad in seiten:
                html = pfad.read_text(encoding="utf-8")
                neu = upsert_between_markers(html, AUSMAL_START, AUSMAL_END, render_ausmal_box(buch, text), RELATED_START)
                if neu != html:
                    pfad.write_text(neu, encoding="utf-8")
                    geaendert += 1
    print(f"  [OK] {geaendert} Seiten mit Ausmalbuch-Box aktualisiert")
    return geaendert


def main() -> int:
    config = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    books = config["books"]

    print("== Buch-Boxen auf Themenseiten (Welt-Hub je Kategorie) ==")
    any_change = False
    for b in books:
        if b.get("page"):
            any_change |= inject_book_box(b)

    print("\n== Buch-Boxen auf einzelnen Geschichtenseiten ==")
    for b in books:
        any_change |= inject_story_pages(b) > 0

    print("\n== Lernolotls Welt (Cover-Tausch + Bücherregal) ==")
    any_change |= update_welt_page(books)

    print("\n== Ausmalbücher unter passenden Geschichten ==")
    any_change |= inject_ausmal(config.get("ausmalbuecher", [])) > 0

    print("\nFertig." if any_change else "\nKeine Änderungen nötig (bereits aktuell).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
