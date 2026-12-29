#!/usr/bin/env python3
"""Ehrliches Änderungsdatum je Seite (29.12.2026) – GLEICHE Datei in allen vier GitHub-Seiten (scripts/seiten_datum.py).

Google glaubt <lastmod> in der Sitemap nur, wenn es stimmt. Deshalb zählt hier nur eine Änderung am eigentlichen TEXT einer Seite.
NICHT gezählt werden: Menü, Fußzeile, Kästen und Hinweise, die auf vielen Seiten gleich stehen, Querverweise, Kopfangaben,
Skripte, Gestaltung, Tippfehler und ausgetauschte Namen. Verglichen werden alle früheren Fassungen aus der Git-Historie,
egal ob von Hand oder automatisch gespeichert. Braucht die volle Historie (actions/checkout mit fetch-depth: 0).

    daten()  →  {"pfad/seite.html": "2026-12-22", …}        Ansehen: python3 scripts/seiten_datum.py
"""
from __future__ import annotations

import re
import subprocess
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
MIN_WOERTER = 15           # so viele Wörter müssen mindestens anders sein …
# Automatisch eingesetzte Kästen stehen zwischen <!-- NAME-START --> und <!-- NAME-END -->; nur die Produktliste ist echter Inhalt.
KASTEN = re.compile(r"<!--\s*(?!PRODUKTE)([A-Za-z][\w-]*?)[-_]START\s*-->.*?<!--\s*\1[-_]END\s*-->|<!-- bibliothek-link -->.*?<!-- /bibliothek-link -->", re.S)
MIN_VERSCHIEDENE = 6       # … und so viele verschiedene (sonst nur Name oder Tippfehler ausgetauscht)
WEG = {"script", "style", "noscript", "svg", "nav", "footer", "template", "select", "button", "title"}
BLOCK = {"p", "div", "li", "ul", "ol", "h1", "h2", "h3", "h4", "h5", "h6", "section", "article", "main", "aside", "header", "table", "tr", "td",
         "th", "blockquote", "figure", "figcaption", "br", "hr", "details", "summary", "dt", "dd", "dl", "body", "form", "label"}


class _Text(HTMLParser):
    """Zerlegt eine Seite in Textstücke: (Text, steht komplett in einem Link?)."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.weg, self.link, self.teile, self.puffer, self.frei = [], 0, [], [], False

    def schluss(self):
        t = re.sub(r"\s+", " ", "".join(self.puffer)).strip().lower()
        if t:
            self.teile.append((t, not self.frei))
        self.puffer, self.frei = [], False

    def handle_starttag(self, tag, attrs):
        if tag in WEG:
            self.weg.append(tag)
        elif tag in BLOCK:
            self.schluss()
        elif tag == "a":
            self.link += 1

    def handle_endtag(self, tag):
        if self.weg and tag in self.weg:
            while self.weg and self.weg.pop() != tag:
                pass
        elif tag in BLOCK:
            self.schluss()
        elif tag == "a" and self.link:
            self.link -= 1

    def handle_data(self, data):
        if self.weg:
            return
        self.puffer.append(data)
        if data.strip() and not self.link:
            self.frei = True


def stuecke(html: str) -> list[tuple[str, bool]]:
    p = _Text()
    p.feed(KASTEN.sub(" ", html))
    p.close()
    p.schluss()
    return p.teile


def woerter(teile: list[tuple[str, bool]], rahmen: set[str]) -> Counter:
    eigene = [(t, nur_link) for t, nur_link in teile if t not in rahmen]
    text = [t for t, nur_link in eigene if not nur_link]
    links = [t for t, nur_link in eigene if nur_link]
    if len(" ".join(links)) > len(" ".join(text)):          # Übersichtsseite: dort SIND die Links der Inhalt
        text += links
    return Counter(re.findall(r"\w{2,}", " ".join(text)))


def wesentlich(a: Counter, b: Counter) -> bool:
    d = (a - b) + (b - a)
    return sum(d.values()) >= MIN_WOERTER and len(d) >= MIN_VERSCHIEDENE


def rahmen_finden(je_datei: dict[str, set[str]]) -> set[str]:
    """Textstücke, die (jetzt oder früher) auf vielen Seiten standen: Menüs, Hinweise, Werbekästen."""
    n = Counter(t for texte in je_datei.values() for t in texte)
    grenze = max(4, round(len(je_datei) * 0.04))
    return {t for t, z in n.items() if z > grenze}


def _git(*a: str, eingabe: bytes | None = None) -> bytes:
    return subprocess.run(["git", "-c", "core.quotepath=off", *a], cwd=REPO, input=eingabe, capture_output=True, check=True).stdout


def fassungen() -> dict[str, list[tuple[str, str]]]:
    """{pfad: [(Datum, Blob), …]} – neueste zuerst, nur Dateien, die es noch gibt."""
    jetzt = set(_git("ls-files", "*.html").decode("utf-8").splitlines())
    aus, tag = defaultdict(list), ""
    for z in _git("log", "--format=@@%cs", "--raw", "--no-abbrev", "--no-renames", "--", "*.html").decode("utf-8", "replace").splitlines():
        if z.startswith("@@"):
            tag = z[2:]
        elif z.startswith(":") and "\t" in z:
            kopf, pfad = z.split("\t", 1)
            blob = kopf.split()[3]
            if pfad in jetzt and set(blob) != {"0"}:
                aus[pfad].append((tag, blob))
    return aus


def _inhalte(blobs: list[str]):
    roh, i = _git("cat-file", "--batch", eingabe=("\n".join(blobs) + "\n").encode()), 0
    for b in blobs:
        ende = roh.index(b"\n", i)
        laenge = int(roh[i:ende].split()[2])
        yield b, roh[ende + 1:ende + 1 + laenge].decode("utf-8", "replace")
        i = ende + 1 + laenge + 1


def daten() -> dict[str, str]:
    alle = fassungen()
    blobs = sorted({b for v in alle.values() for _, b in v})
    teile = {}
    for i in range(0, len(blobs), 400):
        for b, html in _inhalte(blobs[i:i + 400]):
            teile[b] = stuecke(html)
    rahmen = rahmen_finden({p: {t for _, b in v for t, _l in teile[b]} for p, v in alle.items()})
    aus = {}
    for pfad, v in alle.items():
        heute = woerter(teile[v[0][1]], rahmen)
        datum = v[0][0]
        for tag, blob in v[1:]:
            if wesentlich(heute, woerter(teile[blob], rahmen)):
                break
            datum = min(datum, tag)
        aus[pfad] = datum
    return aus


if __name__ == "__main__":
    d = daten()
    for tag, n in sorted(Counter(d.values()).items()):
        print(tag, n)
