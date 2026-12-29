#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Reels-Autopilot (Instagram „lernolotl“), 26.12.2026
===================================================
Baut reels/plan.json: welches Reel an welchem Tag erscheint, mit Videoadresse, Titelbild und Beschreibung.
Eine geplante Aufgabe von Claude liest den Plan montags und freitags gegen 19:10 Uhr und postet das Reel mit dem heutigen Datum.
Reihenfolge ändern: Liste ORDNUNG anpassen und neu starten. Aussetzen: Nummer aus ORDNUNG nehmen.
Schon geplante Reels bleiben, wie sie sind; im Ordner müssen nur die neuen liegen.
Aufruf:  python3 scripts/reels_plan.py <Ordner mit Reel_XX_*.mp4, Reel_XX_Cover.jpg, Reel_XX_Texte.txt>
Instagram erlaubt seit Dezember 2025 höchstens 5 Hashtags: Es bleiben die ersten vier und #lernolotl.
"""
import datetime as dt
import glob
import json
import os
import re
import shutil
import sys

START = dt.date(2026, 12, 28)      # Montag
ORDNUNG = """06 28 13 41 18 33 32 46 47 48 40 31 42 54 08 29 17 30 49 43 55 15 50 10 51 04 16 53 05 52 35 14 07 38 12 19 36 26 09 44 37 23 11 20 27 24 21 45""".split()   # 29.12.2026: Buch-Reels 29–33 und 50–53 dazwischen, Ausmalbücher 54 und 55
WEB = "https://www.lernolotl.de/reels/"


def main():
    q = sys.argv[1]
    assert len(ORDNUNG) == len(set(ORDNUNG))
    tag, plan = START, []
    alt = {r["nr"]: r for r in json.load(open("reels/plan.json", encoding="utf-8"))["reels"]}
    for nr in ORDNUNG:
        if nr in alt and not os.path.exists(f"{q}/Reel_{nr}_Texte.txt"):   # schon im Repo und nicht neu geliefert: nur das Datum neu
            plan.append(dict(alt[nr], datum=tag.isoformat()))
            tag += dt.timedelta(days=4 if tag.weekday() == 0 else 3)
            continue
        t = open(f"{q}/Reel_{nr}_Texte.txt", encoding="utf-8").read().replace("\r\n", "\n")
        text = re.search(r"--- INSTAGRAM[^\n]*\n(.*?)\n--- YOUTUBE", t, re.S).group(1).strip()
        rumpf, tags = text.rsplit("\n\n", 1)
        tags = tags.split()
        assert all(x.startswith("#") for x in tags), nr
        rest = [x for x in tags if x != "#lernolotl"][:4]
        text = rumpf + "\n\n" + " ".join(rest + ["#lernolotl"])
        assert len(text) <= 2200 and text.count("#") <= 5, nr
        video, = glob.glob(f"{q}/Reel_{nr}_*.mp4")
        shutil.copy(video, f"reels/reel-{nr}.mp4")
        shutil.copy(f"{q}/Reel_{nr}_Cover.jpg", f"reels/reel-{nr}.jpg")
        plan.append({"nr": nr, "datum": tag.isoformat(), "name": os.path.basename(video)[8:-4].replace("_", " "), "video_url": f"{WEB}reel-{nr}.mp4",
                     "cover_url": f"{WEB}reel-{nr}.jpg", "ziel": re.search(r"Ziel-Seite: (\S+)", t).group(1), "caption": text})
        tag += dt.timedelta(days=4 if tag.weekday() == 0 else 3)
    with open("reels/plan.json", "w", encoding="utf-8") as f:
        json.dump({"_info": "Reels-Autopilot: siehe scripts/reels_plan.py. Ein Reel pro Datum, montags und freitags.", "reels": plan}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    for p in plan:
        print(dt.date.fromisoformat(p["datum"]).strftime("%a %d.%m.%Y"), p["nr"], p["name"], p["ziel"])


if __name__ == "__main__":
    main()
