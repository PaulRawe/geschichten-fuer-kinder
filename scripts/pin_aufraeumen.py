#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pin-Autopilot: alte Pins aufraeumen
===================================

Pinterest holt jeden neuen Pin innerhalb von 24 Stunden aus der Liste und
speichert das Bild danach selbst. Unser Bild wird dann nicht mehr gebraucht.

Dieses Skript laeuft jeden Morgen vor scripts/pin_feed.py und
  - loescht das Bild jedes Pins, dessen Datum mehr als FRIST_TAGE zurueckliegt,
  - verschiebt seinen Eintrag aus pins/plan.json nach pins/erledigt.json
    (nur Text, als Nachweis, was wann gepinnt wurde).

Damit keine Liste leer wird, bleibt pro Pinnwand immer der neueste schon
freigegebene Pin stehen. Bereits veroeffentlichte Pins bei Pinterest bleiben
unberuehrt - Pinterest loescht nichts, wenn ein Eintrag aus der Liste verschwindet.

Von Hand testen (aendert nichts):
    python3 scripts/pin_aufraeumen.py --datum 2027-02-01 --probe
"""

import argparse
import datetime as dt
import json
import os
import sys
from zoneinfo import ZoneInfo

FRIST_TAGE = 30
PLAN = "pins/plan.json"
ERLEDIGT = "pins/erledigt.json"
TZ = ZoneInfo("Europe/Berlin")


def speichern(pfad, daten):
    with open(pfad, "w", encoding="utf-8") as f:
        json.dump(daten, f, ensure_ascii=False, indent=1)
        f.write("\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datum", help="so tun, als wäre heute dieses Datum (JJJJ-MM-TT)")
    ap.add_argument("--probe", action="store_true", help="nur anzeigen, nichts ändern")
    args = ap.parse_args()
    heute = dt.date.fromisoformat(args.datum) if args.datum else dt.datetime.now(TZ).date()
    grenze = heute - dt.timedelta(days=FRIST_TAGE)

    plan = json.load(open(PLAN, encoding="utf-8"))
    pins = plan["pins"]
    datum = lambda p: dt.date.fromisoformat(p["datum"])

    # pro Pinnwand den neuesten freigegebenen Pin behalten
    behalten = {}
    for p in pins:
        if datum(p) <= heute:
            alt = behalten.get(p["feed"])
            if alt is None or (datum(p), p["id"]) > (datum(alt), alt["id"]):
                behalten[p["feed"]] = p
    behalten_ids = {p["id"] for p in behalten.values()}

    weg = [p for p in pins if datum(p) <= grenze and p["id"] not in behalten_ids]
    if not weg:
        print(f"{heute}: nichts aufzuräumen (Frist {FRIST_TAGE} Tage).")
        return 0

    bleibt = [p for p in pins if p not in weg]
    noch_gebraucht = {p["bild"] for p in bleibt}
    geloescht = 0
    for p in weg:
        if p["bild"] not in noch_gebraucht and os.path.exists(p["bild"]):
            geloescht += 1
            if not args.probe:
                os.remove(p["bild"])

    print(f"{heute}: {len(weg)} Pins älter als {grenze} → erledigt, {geloescht} Bilder gelöscht"
          f"{' (Probe, nichts geändert)' if args.probe else ''}.")
    if args.probe:
        return 0

    erledigt = json.load(open(ERLEDIGT, encoding="utf-8")) if os.path.exists(ERLEDIGT) else {
        "_info": "Pins, die schon bei Pinterest sind. Bild gelöscht, Text bleibt hier als Nachweis.",
        "pins": []}
    for p in weg:
        eintrag = {k: v for k, v in p.items() if k != "bild"}
        eintrag["aufgeraeumt"] = heute.isoformat()
        erledigt["pins"].append(eintrag)
    plan["pins"] = bleibt
    speichern(PLAN, plan)
    speichern(ERLEDIGT, erledigt)
    return 0


if __name__ == "__main__":
    sys.exit(main())
