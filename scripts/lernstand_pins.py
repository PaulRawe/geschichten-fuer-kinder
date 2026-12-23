#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lernstands-Pins für den Pin-Autopilot (IDs LS..), 23.12.2026
============================================================
Werben für die Landingpage „Wo steht mein Kind?“ (creator.lernolotl.de/fuer/eltern/lernstand-testen/).
Drei Arten:  aufgabe = echte Aufgabe aus dem Check  ·  foto = echte Ansicht (Ergebnis, Mappe)  ·  liste = 4 Punkte
Zeitplan: dicht rund um die Halbjahreszeugnisse (29.01. viele Länder, 05.02. MV/SN, 08.–12.02. NRW, 19.02. BY),
danach locker: Osterferien, Sommerferien, Schulstart.
Textregeln: „Hinweis, keine Diagnose“, nie „Test auf Rechenschwäche/LRS“, kein Notenversprechen, keine Namen.
Jeder LS-Pin hat in plan.json "nur_wenn_online": true – pin_feed.py gibt ihn erst frei, wenn die Zielseite da ist.

Aufruf (braucht Playwright):  python3 scripts/lernstand_pins.py
Bilder der Aufgaben: pins/quellen/lernstand/
"""
import html
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LINK = "https://creator.lernolotl.de/fuer/eltern/lernstand-testen/"
ENDE = " Kostenlos und ohne Anmeldung. Ein Hinweis, keine Diagnose."
FEED = {"zuhause": "lernen-zu-hause-tipps-fuer-grundschuleltern", "mathe": "mathe-ueben-zu-hause-grundschule",
        "deutsch": "lesen-und-rechtschreibung-ueben-grundschule", "englisch": "englisch-grundschule-ueben-zu-hause",
        "motivation": "hausaufgaben-und-motivation-grundschule", "adhs": "adhs-und-autismus-lernen-zu-hause"}
TAGS = {"zuhause": "#Grundschule #Elterntipps #LernenZuHause #Lernstand #Lernolotl", "mathe": "#MatheÜben #Grundschule #Elterntipps #Lernstand #Lernolotl",
        "deutsch": "#DeutschÜben #Rechtschreibung #Grundschule #Lernstand #Lernolotl", "englisch": "#EnglischGrundschule #EnglischLernen #Lernstand #Lernolotl",
        "motivation": "#Hausaufgaben #Grundschule #Elterntipps #Lernstand #Lernolotl", "adhs": "#ADHS #Autismus #LernenZuHause #Grundschule #Lernolotl"}

# (Datum, Art, Pinnwand, Überschrift, Unterzeile, Etikett, Bild oder Punkte, Pin-Titel, Beschreibung)
PINS = [
 ("2026-12-26", "liste", "zuhause", "Wo steht mein Kind?", "Lernstand in der Grundschule kostenlos prüfen", "Klasse 1–4",
  ["Fach und Klasse wählen", "Dein Kind löst Aufgaben am Bildschirm", "Du siehst: Das klappt, hier fangt ihr an", "Mit passenden Blättern üben"],
  "Lernstand testen Grundschule – wo steht mein Kind?", "Mathe, Deutsch oder Englisch: Der Lernstands-Check zeigt dir Thema für Thema, was schon sitzt und wo sich Üben lohnt."),
 ("2027-01-04", "aufgabe", "mathe", "Kann dein Kind das schon sicher?", "Plus über den Zehner", "Aufgabe aus dem Check", "m_plus100",
  "Plus bis 100 mit Übergang – sitzt es schon?", "Beim Plusrechnen über den Zehner stocken viele Kinder. Der Lernstands-Check Mathe findet heraus, ob es daran liegt oder an einer Grundlage davor."),
 ("2027-01-06", "aufgabe", "deutsch", "Zwei Wörter. Nur eins stimmt.", "Doppelte Mitlaute sicher schreiben", "Aufgabe aus dem Check", "d_doppel",
  "Doppelte Mitlaute: Welches Wort ist richtig?", "Antippen statt Diktat: Der Lernstands-Check Deutsch zeigt, welche Rechtschreibregeln dein Kind schon kann und welche ihr noch üben könnt."),
 ("2026-12-29", "foto", "zuhause", "So sieht das Ergebnis aus", "Was klappt? Wo geht es los?", "echte Ansicht", "m_erg",
  "Lernstand in Mathe auf einen Blick – Klasse 1–4", "Keine Note, kein Vergleich mit anderen Kindern. Nach dem Check siehst du eine kurze Liste: Das klappt schon, hier fangt ihr an, das kommt danach."),
 ("2027-01-10", "aufgabe", "englisch", "Versteht dein Kind diesen Satz?", "Englisch in Klasse 3 und 4", "Aufgabe aus dem Check", "e_where",
  "Englisch Klasse 3 und 4: Was kann mein Kind schon?", "Wörter und kurze Sätze lesen und verstehen: Der Lernstands-Check Englisch zeigt, welche Themen sitzen. Hören und Sprechen prüft er nicht."),
 ("2027-01-12", "liste", "mathe", "Lücken in Mathe finden", "Schritt für Schritt zurück zur Grundlage", "So geht der Check",
  ["Aufgaben passend zur Klasse", "Klappt es, geht es weiter", "Klappt es nicht, sucht der Check die Grundlage", "Du siehst, wo ihr anfangt"],
  "Mathe-Lücken finden in der Grundschule – so geht’s", "Oft fehlt nicht das neue Thema, sondern etwas aus dem Schuljahr davor. Der Lernstands-Check Mathe geht so weit zurück, bis die fehlende Grundlage gefunden ist."),
 ("2027-01-14", "liste", "zuhause", "Bald gibt es Zeugnisse", "4 Fragen, die dir jetzt mehr sagen als eine Note", "Halbjahr",
  ["Was kann mein Kind schon sicher?", "Wo braucht es noch Zeit?", "Was ist der nächste kleine Schritt?", "Was frage ich die Lehrkraft?"],
  "Halbjahreszeugnis Grundschule: 4 Fragen für Eltern", "Vor dem Zeugnis in Ruhe schauen, wo dein Kind steht: Der Lernstands-Check zeigt es dir in Mathe, Deutsch und Englisch."),
 ("2027-01-16", "aufgabe", "deutsch", "Sprecht? Spricht? Spreche?", "Verben richtig beugen", "Aufgabe aus dem Check", "d_verben",
  "Verben beugen Grundschule: Kann dein Kind das schon?", "Ich spreche, du sprichst, er … Der Lernstands-Check Deutsch prüft Lesen, Rechtschreibung und Grammatik zum Antippen."),
 ("2027-01-18", "aufgabe", "mathe", "Schriftlich minus: sitzt das?", "Mit Übertrag rechnen", "Aufgabe aus dem Check", "m_schriftminus",
  "Schriftliche Subtraktion Klasse 3: Kann mein Kind das?", "Rechnen auf Papier ist erlaubt. Klappt es noch nicht, zeigt der Lernstands-Check Mathe, was ihr vorher üben könnt."),
 ("2027-01-20", "liste", "zuhause", "Eine Drei in Mathe. Und jetzt?", "Die Note sagt nicht, woran es liegt", "Tipp für Eltern",
  ["Nicht alles wiederholen", "Erst herausfinden, was fehlt", "Zwei oder drei Themen auswählen", "Kurz und regelmäßig üben"],
  "Schlechte Note in Mathe? So findest du heraus, was fehlt", "Eine Note zeigt nicht, welches Thema fehlt. Der Lernstands-Check hilft dir, gezielt anzufangen statt alles zu wiederholen."),
 ("2027-01-22", "aufgabe", "englisch", "What time is it?", "Uhrzeiten auf Englisch verstehen", "Aufgabe aus dem Check", "e_time",
  "Englische Uhrzeit Klasse 4: Versteht dein Kind sie?", "Uhrzeit, Zahlen, Wetter, Essen: Der Lernstands-Check Englisch für Klasse 3 und 4 zeigt, welche Wörter und Sätze schon sitzen."),
 ("2027-01-24", "liste", "motivation", "Gezielt üben statt alles wiederholen", "Spart Zeit und Streit am Nachmittag", "Tipp für Eltern",
  ["Erst prüfen, was schon klappt", "Höchstens drei Themen auswählen", "Kurze Einheiten, ein Blatt genügt", "Fortschritte zeigen und loben"],
  "Gezielt üben in der Grundschule – ohne Streit", "Kinder üben lieber, wenn es das richtige Thema ist und nicht zu lange dauert. Der Lernstands-Check zeigt dir, wo ihr anfangt."),
 ("2027-01-26", "liste", "zuhause", "Elterngespräch? Gut vorbereitet!", "Diese 4 Dinge helfen dir", "zum Merken",
  ["Notieren, was zu Hause gut klappt", "Themen aufschreiben, bei denen es hakt", "Ergebnis vom Check ausdrucken", "Fragen: Was üben wir als Nächstes?"],
  "Elterngespräch Grundschule vorbereiten – 4 Tipps", "Mit einer kurzen Übersicht redet es sich leichter. Das Ergebnis vom Lernstands-Check kannst du ausdrucken und mitnehmen."),
 ("2027-01-28", "liste", "mathe", "Mathe im Zeugnis: So geht es weiter", "In 4 ruhigen Schritten", "Halbjahr",
  ["Zeugnis lesen und kurz liegen lassen", "Lernstand prüfen, ohne Zeitdruck", "Das erste Thema auswählen", "Mit einem Blatt anfangen"],
  "Halbjahreszeugnis Mathe: So könnt ihr jetzt üben", "Der Lernstands-Check Mathe zeigt, welches Thema zuerst dran ist. Danach führt euch der Übungsplan Blatt für Blatt weiter."),
 ("2027-01-29", "liste", "zuhause", "Das Zeugnis ist da", "Was deinem Kind jetzt guttut", "für heute",
  ["Erst loben, was gelungen ist", "Heute nicht üben", "In ein paar Tagen: schauen, wo es hakt", "Gemeinsam ein kleines Ziel wählen"],
  "Zeugnistag Grundschule: Was Kindern jetzt guttut", "Heute zählt das Lob. In ein paar Tagen könnt ihr in Ruhe schauen, wo sich Üben lohnt – mit dem Lernstands-Check für Mathe, Deutsch und Englisch."),
 ("2027-01-31", "foto", "deutsch", "Deutsch: Wo hakt es genau?", "Lesen, Rechtschreibung oder Grammatik?", "echte Ansicht", "d_erg",
  "Deutsch Grundschule: Lücken finden in Klasse 1–4", "„Deutsch“ ist viel auf einmal. Der Lernstands-Check trennt Lesen, Rechtschreibung und Grammatik und zeigt dir, womit ihr anfangt."),
 ("2027-02-02", "foto", "zuhause", "Nach dem Check: die passenden Blätter", "Gratis-Blätter oder eine Fördermappe", "echte Ansicht", "d_mappe",
  "Passende Übungsblätter finden – genau zum Thema", "Nach dem Check bekommst du passende Gratis-Blätter. Oder du erstellst mit Konto eine Fördermappe mit neuen Blättern und Lösungen – den Preis in Seiten siehst du vorher."),
 ("2027-02-04", "aufgabe", "mathe", "Der Sprung über die Zehn", "Diese Grundlage braucht dein Kind immer wieder", "Aufgabe aus dem Check", "m_mit20",
  "Zehnerübergang: Kann mein Kind das sicher?", "Rechnen über die Zehn brauchen Kinder später auch beim schriftlichen Rechnen. Der Lernstands-Check Mathe zeigt, ob diese Grundlage schon sitzt."),
 ("2027-02-06", "aufgabe", "deutsch", "Mit ie oder mit i?", "Eins von beiden ist richtig", "Aufgabe aus dem Check", "d_ie",
  "Wörter mit ie oder i: Welche Schreibweise stimmt?", "Der Lernstands-Check Deutsch prüft Regeln wie ie, ck, tz und doppelte Mitlaute – zum Antippen, ohne Diktat."),
 ("2027-02-09", "liste", "motivation", "Zeugnis ohne Streit", "4 Sätze, die deinem Kind helfen", "zum Merken",
  ["„Darauf kannst du stolz sein.“", "„Was fandest du schwer?“", "„Wir suchen uns ein Thema aus.“", "„Ich helfe dir beim Anfangen.“"],
  "Halbjahreszeugnis besprechen: 4 Sätze, die helfen", "Ein Zeugnis ist ein guter Anlass, zusammen den nächsten kleinen Schritt zu suchen. Der Lernstands-Check hilft euch beim Aussuchen."),
 ("2027-02-11", "aufgabe", "mathe", "Teilen mit Rest: Weiß dein Kind, wie’s geht?", "Hier zeigt sich, ob das Einmaleins sitzt", "Aufgabe aus dem Check", "m_rest",
  "Teilen mit Rest Klasse 3: Sitzt es schon?", "Hakt es beim Teilen, liegt es manchmal am Einmaleins. Der Lernstands-Check Mathe schaut nach und zeigt, was ihr zuerst üben könnt."),
 ("2027-02-14", "aufgabe", "englisch", "Was heißt das auf Deutsch?", "Kurze Sätze rund ums Essen", "Aufgabe aus dem Check", "e_food",
  "Englisch Grundschule: Kurze Sätze verstehen", "Auch wenn du selbst unsicher in Englisch bist: Der Lernstands-Check wertet die Antworten aus und zeigt, welche Themen dein Kind schon kann."),
 ("2027-02-16", "liste", "zuhause", "Klasse 4: Was sollte sitzen?", "Vor dem Wechsel in Ruhe nachschauen", "Klasse 4",
  ["Schriftlich rechnen und Einmaleins", "Texte lesen und verstehen", "Wichtige Rechtschreibregeln", "Einfache Sätze auf Englisch"],
  "Klasse 4: Was sollte mein Kind können? Kurz prüfen", "Vor der weiterführenden Schule lohnt ein ruhiger Blick auf die Grundlagen. Der Lernstands-Check für Klasse 4 zeigt sie dir Thema für Thema."),
 ("2027-02-19", "liste", "mathe", "Übungsplan Mathe: immer nur ein Blatt", "Der Plan sagt, was als Nächstes dran ist", "Klasse 1–4",
  ["Mit dem Check anfangen", "Das nächste Blatt machen", "Sitzt es, kommt das nächste Thema", "Nach 7 und 28 Tagen kurz wiederholen"],
  "Übungsplan Mathe Grundschule – Blatt für Blatt", "Du musst nichts planen: Nach dem Lernstands-Check zeigt der Übungsplan immer genau ein nächstes Blatt. Die ersten Prüfblätter sind kostenlos."),
 ("2027-02-22", "aufgabe", "deutsch", "Präsens, Präteritum oder Perfekt?", "Zeitformen erkennen", "Aufgabe aus dem Check", "d_zeitformen",
  "Zeitformen Grundschule: Erkennt dein Kind sie?", "„Du schriebst ins Heft“ – welche Zeitform ist das? Der Lernstands-Check Deutsch zeigt, ob dein Kind die Zeitformen schon unterscheidet."),
 ("2027-02-26", "liste", "motivation", "Kurz üben – aber das Richtige", "So findet ihr euer Thema", "Tipp für Eltern",
  ["Ein ruhiger Moment, nicht nach langem Schultag", "Dein Kind arbeitet allein", "Pausen sind jederzeit erlaubt", "Danach zwei oder drei Themen auswählen"],
  "Was soll mein Kind üben? So findest du es heraus", "Nicht raten, sondern kurz nachschauen: Der Lernstands-Check passt die Aufgaben an dein Kind an und zeigt, wo sich Üben lohnt."),
 ("2027-03-03", "aufgabe", "mathe", "Welche Zahl ist das?", "Zahlen bis 1000 schreiben", "Aufgabe aus dem Check", "m_zahlen1000",
  "Zahlen bis 1000: Schreibt dein Kind sie richtig?", "Achthundertsechsundsiebzig: Zehner und Einer werden leicht vertauscht. Der Lernstands-Check Mathe zeigt, ob dein Kind große Zahlen sicher schreibt."),
 ("2027-03-08", "liste", "adhs", "Lernstand prüfen – ganz ohne Druck", "Ruhig und übersichtlich", "ohne Zeitdruck",
  ["Immer nur eine Aufgabe zu sehen", "Keine Uhr, die läuft", "Pause, wann ihr wollt", "„Das hatte ich noch nicht“ ist kein Fehler"],
  "Lernstand testen ohne Druck – ruhig gestaltet", "Eine Aufgabe nach der anderen, keine Uhr, Pausen jederzeit: Der Lernstands-Check ist bewusst ruhig gestaltet. Ihr könnt auch morgen weitermachen."),
 ("2027-03-13", "liste", "zuhause", "Osterferien: Was lohnt sich?", "Zwei Themen reichen völlig", "Ferien",
  ["Vor den Ferien kurz den Stand prüfen", "Höchstens zwei Themen auswählen", "Kurze Einheiten am Vormittag", "Und dann: raus und spielen"],
  "Üben in den Osterferien – was lohnt sich wirklich?", "Ferien sind zum Erholen da. Wenn ihr üben möchtet, zeigt der Lernstands-Check, welche ein oder zwei Themen sich lohnen."),
 ("2027-04-12", "liste", "zuhause", "Hat das Üben geholfen?", "Nach etwa sechs Wochen nochmal prüfen", "zum Merken",
  ["Den Check einfach wiederholen", "Alt und neu vergleichen", "Fortschritte zusammen feiern", "Das nächste Thema aussuchen"],
  "Lernfortschritt sehen: den Lernstand nochmal prüfen", "Nach etwa sechs Wochen Üben lohnt ein zweiter Lernstands-Check. So sieht auch dein Kind, was dazugekommen ist."),
 ("2027-05-10", "aufgabe", "mathe", "Einmaleins: sicher oder noch gezählt?", "Kurz nachschauen lohnt sich", "Aufgabe aus dem Check", "m_malgeteilt",
  "Einmaleins: Sitzt es schon sicher?", "Vieles in Klasse 3 und 4 baut auf dem Einmaleins auf. Der Lernstands-Check Mathe zeigt, ob dein Kind es sicher kann."),
 ("2027-06-18", "liste", "zuhause", "Bald Sommerferien", "Vorher kurz schauen statt später rätseln", "Schuljahresende",
  ["Lernstand vor den Ferien prüfen", "Ergebnis ausdrucken und aufheben", "Erst mal richtig Ferien machen", "Vor dem Schulstart ein, zwei Themen auffrischen"],
  "Vor den Sommerferien: Wo steht mein Kind?", "Am Ende des Schuljahres kurz prüfen, was sitzt. Dann wisst ihr, was ihr vor dem Schulstart auffrischen könnt – und habt wirklich Ferien."),
 ("2027-08-02", "liste", "zuhause", "Vor dem neuen Schuljahr", "Was ist nach den Ferien noch da?", "Schulstart",
  ["Check für die alte Klasse machen", "Vergessenes ist normal", "Ein oder zwei Themen auffrischen", "Mit gutem Gefühl starten"],
  "Schulstart Grundschule: Wissen kurz auffrischen", "Nach den Ferien ist manches eingerostet. Der Lernstands-Check zeigt, was noch sitzt und was ihr kurz auffrischen könnt."),
 ("2027-09-14", "foto", "zuhause", "Neues Schuljahr, neuer Blick", "Was klappt? Wo geht es los?", "echte Ansicht", "d_erg",
  "Neues Schuljahr: Lernstand in der Grundschule prüfen", "Ein guter Zeitpunkt, um in Ruhe zu schauen, wo dein Kind steht – in Mathe und Deutsch ab Klasse 1, in Englisch ab Klasse 3."),
]
FIGUREN = ["happy", "reading", "waving", "thinking"]


def seite(i, p):
    datum, art, brett, kopf, unter, etikett, inhalt = p[:7]
    e = html.escape
    if art == "liste":
        mitte = '<div class="karte liste">' + "".join(f"<div><i>{n}</i><span>{e(x)}</span></div>" for n, x in enumerate(inhalt, 1)) + "</div>"
    else:
        mitte = f'<div class="karte {art}"><img src="file://{REPO}/pins/quellen/lernstand/{inhalt}.webp"></div>'
    f = lambda n, g: f"@font-face{{font-family:N;font-weight:{g};src:url(file://{REPO}/fonts/nunito-latin-{g}-normal.woff2)}}"
    chips = ["kostenlos", "ohne Anmeldung", "Klasse 3–4" if brett == "englisch" else "Klasse 1–4"]
    return f"""<meta charset=utf-8><style>{f('',600)}{f('',700)}{f('',800)}{f('',900)}*{{box-sizing:border-box;margin:0}}body{{width:1000px;height:1500px;font-family:N;background:#eef6f0;display:flex;flex-direction:column;color:#1f2d26}}
.o{{background:#2f7d58;color:#fff;padding:52px 60px 44px;min-height:360px}}.o small{{font-size:32px;font-weight:700}}.o small b{{background:#fff;color:#2f7d58;border-radius:30px;padding:4px 20px;margin-left:8px}}
h1{{font-size:78px;line-height:1.08;font-weight:900;margin:22px 0 14px;letter-spacing:-1px;text-wrap:balance}}.o p{{font-size:37px;font-weight:600;line-height:1.25}}
.m{{flex:1;position:relative;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:36px;padding:44px 50px 30px}}.karte{{background:#fff;border-radius:30px;box-shadow:0 14px 40px rgba(20,60,40,.18);width:100%;overflow:hidden;position:relative}}
.karte.aufgabe,.karte.foto{{padding:26px 20px}}.karte img{{display:block;width:100%;max-height:600px;object-fit:cover;object-position:top}}.liste{{padding:40px 46px;display:flex;flex-direction:column;gap:26px}}.liste div{{display:flex;gap:26px;align-items:center;font-size:42px;font-weight:800;line-height:1.18}}
.liste i{{flex:none;width:66px;height:66px;border-radius:50%;background:#2f7d58;color:#fff;display:grid;place-items:center;font-style:normal;font-size:38px;font-weight:900}}
.e{{position:absolute;right:36px;top:18px;background:#ffcf4d;border-radius:30px;padding:10px 28px;font-size:32px;font-weight:800;z-index:2;box-shadow:0 5px 14px rgba(0,0,0,.14)}}
.c{{display:flex;gap:16px}}.c span{{border:3px solid #2f7d58;border-radius:16px;background:#fff;color:#22573f;font-size:31px;font-weight:800;padding:8px 20px;white-space:nowrap}}
.u{{background:#dff1e6;padding:26px 60px;display:flex;gap:36px;align-items:center;height:280px}}.u img{{height:215px}}.u b{{font-size:50px;font-weight:900;color:#2f7d58;line-height:1.08;display:block}}.u p{{font-size:29px;font-weight:700;margin:8px 0 12px}}.u span{{background:#2f7d58;color:#fff;border-radius:14px;padding:9px 22px;font-size:33px;font-weight:800;display:inline-block}}</style>
<div class=o><small>für Eltern · <b>Lernstands-Check</b></small><h1>{e(kopf)}</h1><p>{e(unter)}</p></div>
<div class=m><div class=e>{e(etikett)}</div>{mitte}<div class=c>{''.join(f'<span>✓ {c}</span>' for c in chips)}</div></div>
<div class=u><img src="file://{REPO}/lernolotl-{FIGUREN[i % 4]}.png"><div><b>Wo steht mein Kind?</b><p>Ein Hinweis, keine Diagnose</p><span>creator.lernolotl.de</span></div></div>"""


def main():
    from playwright.sync_api import sync_playwright
    plan_pfad = os.path.join(REPO, "pins", "plan.json")
    plan = json.load(open(plan_pfad, encoding="utf-8"))
    namen = {p["feed"]: p["pinnwand"] for p in plan["pins"]}
    neu = []
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=os.environ.get("CHROME") or None)
        s = b.new_page(viewport={"width": 1000, "height": 1500})
        tmp = os.path.join(REPO, "pins", "_tmp.html")
        for i, p in enumerate(PINS):
            nr = f"LS{i + 1:02d}"
            open(tmp, "w", encoding="utf-8").write(seite(i, p))
            s.goto("file://" + tmp)
            s.evaluate("document.fonts.ready")
            zu_voll = s.evaluate("[document.documentElement.scrollHeight, document.documentElement.scrollWidth, ...[...document.querySelectorAll('.m')].map(m => m.scrollHeight - m.clientHeight)]")
            assert zu_voll[0] <= 1500 and zu_voll[1] <= 1000 and zu_voll[2] <= 1, (nr, zu_voll)
            s.screenshot(path=os.path.join(REPO, "pins", "bilder", nr + ".jpg"), type="jpeg", quality=84)
            text = p[8] + ENDE
            assert len(p[7]) <= 100 and len(text) + 2 + len(TAGS[p[2]]) <= 500, (nr, len(p[7]), len(text))
            neu.append({"id": nr, "gruppe": "lernstand", "pinnwand": namen[FEED[p[2]]], "feed": FEED[p[2]], "titel": p[7], "beschreibung": text,
                        "hashtags": TAGS[p[2]], "link": LINK, "bild": f"pins/bilder/{nr}.jpg", "datum": p[0], "nur_wenn_online": True})
        b.close()
        os.remove(tmp)
    plan["pins"] = [p for p in plan["pins"] if not p["id"].startswith("LS")] + neu
    with open(plan_pfad, "w", encoding="utf-8") as f:
        json.dump(plan, f, ensure_ascii=False, indent=1)
        f.write("\n")
    print(f"{len(neu)} Lernstands-Pins, {neu[0]['datum']} bis {neu[-1]['datum']}; insgesamt {len(plan['pins'])} Pins.")


if __name__ == "__main__":
    sys.exit(main())
