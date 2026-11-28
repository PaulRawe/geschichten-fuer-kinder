"""IndexNow (28.11.2026, Reichweite): meldet geänderte Seiten sofort an Bing, Yandex, Seznam, Naver & Co.
Läuft als GitHub Action (.github/workflows/indexnow.yml) nach jedem Hochladen. Nichts von Hand nötig.

  python .github/indexnow/indexnow.py --host <domain> --vorher <sha> --nachher <sha>   nur geänderte .html-Seiten
  python .github/indexnow/indexnow.py --host <domain> --alle                           alle Adressen aus sitemap*.xml

Gemeldet wird nur, was Google & Co. auch sehen sollen: keine noindex-Seiten, keine 404.html, keine Bausteine ohne <title>,
nichts aus Ordnern mit _ oder .
Die Adresse kommt aus dem canonical-Tag der Seite (sonst aus dem Dateipfad).
Schlüsseldatei: /<SCHLÜSSEL>.txt im Hauptordner des Repos – absichtlich öffentlich, kein Geheimnis.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

SCHLUESSEL = "d2dc9a433177a9261b9a4e2ff096dd12"
ZIEL = "https://api.indexnow.org/indexnow"
NOINDEX = re.compile(r'<meta[^>]+name=["\']robots["\'][^>]+content=["\'][^"\']*noindex', re.I)
CANON = re.compile(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)["\']', re.I)
CANON2 = re.compile(r'<link[^>]+href=["\']([^"\']+)["\'][^>]+rel=["\']canonical["\']', re.I)
URL_BLOCK = re.compile(r"<url>(.*?)</url>", re.S)
LOC = re.compile(r"<loc>\s*([^<\s]+)\s*</loc>")


def ausgeschlossen(pfad: str) -> bool:
    teile = pfad.split("/")
    return (not pfad.endswith(".html") or teile[-1] in ("404.html",) or teile[-1].startswith("google")
            or any(t.startswith((".", "_")) for t in teile[:-1]))


def adresse(datei: Path, pfad: str, host: str) -> str | None:
    """Adresse einer Seite oder None, wenn sie nicht gemeldet werden soll."""
    if ausgeschlossen(pfad) or not datei.is_file():
        return None
    html = datei.read_text(encoding="utf-8", errors="replace")
    if NOINDEX.search(html) or "<title" not in html.lower():     # ohne <title> = Baustein (Cookie-Banner, Knopf …), keine Seite
        return None
    m = CANON.search(html) or CANON2.search(html)
    if m and m.group(1).startswith("http"):
        u = m.group(1).split("#")[0]
        return u if u.split("/")[2].lower() == host else None      # canonical zeigt woandershin → nicht melden
    if pfad == "index.html":
        return f"https://{host}/"
    if pfad.endswith("/index.html"):
        return f"https://{host}/{pfad[:-10]}"
    return f"https://{host}/{pfad}"


def aus_sitemaps(host: str) -> list[str]:
    urls: list[str] = []
    for sm in sorted(Path(".").glob("sitemap*.xml")):
        for block in URL_BLOCK.findall(sm.read_text(encoding="utf-8", errors="replace")):
            m = LOC.search(block)
            if m and m.group(1).split("/")[2].lower() == host and m.group(1) not in urls:
                urls.append(m.group(1))
    return urls


def geaendert(vorher: str, nachher: str, host: str) -> list[str]:
    try:
        aus = subprocess.run(["git", "diff", "--name-only", "--diff-filter=AMR", vorher, nachher],
                             capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        return aus_sitemaps(host)
    urls = []
    for pfad in aus.splitlines():
        u = adresse(Path(pfad), pfad, host)
        if u and u not in urls:
            urls.append(u)
    return urls


def senden(host: str, urls: list[str]) -> int:
    for i in range(0, len(urls), 9000):
        daten = json.dumps({"host": host, "key": SCHLUESSEL, "keyLocation": f"https://{host}/{SCHLUESSEL}.txt",
                            "urlList": urls[i:i + 9000]}).encode("utf-8")
        req = urllib.request.Request(ZIEL, data=daten, method="POST",
                                     headers={"Content-Type": "application/json; charset=utf-8",
                                              "User-Agent": "Lernolotl-IndexNow/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            code = e.code
        print(f"{len(urls[i:i + 9000])} Adressen gemeldet → Antwort {code}")
        if code not in (200, 202):
            return 1
    return 0


def main(a: list[str]) -> int:
    host = a[a.index("--host") + 1].lower()
    if not Path(f"{SCHLUESSEL}.txt").is_file():
        print("Schlüsseldatei fehlt im Hauptordner – nichts gemeldet.")
        return 1
    vorher = a[a.index("--vorher") + 1] if "--vorher" in a else ""
    if "--alle" in a or not vorher or set(vorher) == {"0"}:
        urls = aus_sitemaps(host)
    else:
        urls = geaendert(vorher, a[a.index("--nachher") + 1], host)
    print(f"{host}: {len(urls)} Adressen")
    for u in urls[:30]:
        print("  ", u)
    return senden(host, urls) if urls else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
