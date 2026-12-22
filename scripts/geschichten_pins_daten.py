# Erzeugt pins/geschichten_pins.json (Auswahl + Texte der GE-Pins). Danach: python3 scripts/geschichten_pins.py
import re, html, json, os, datetime as dt
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = "https://www.lernolotl.de/"
# (datei, kategorie, unter, abzeichen, hashtag-extra, frage-override)
L = [
 ("angst1.html","gefuehle","Wenn abends ein Schatten Angst macht","Gefühl: Angst","#AngstImDunkeln",None),
 ("bruno.html","gutenacht","Sanft einschlafen mit Bruno Bär","Gute Nacht","#Mond",None),
 ("lernolotl/kita-geschichte-10-abschied-kita.html","welt","Abschied von der Kita – die Schule kommt","Schulstart","#Schulanfang","Worauf freust du dich in der Schule – und was wirst du aus der Kita vermissen?"),
 ("emma-wolkenzauberer.html","maerchen","Ein Märchen über Mut und Fantasie","Märchen","#Wolken",None),
 ("wut1.html","gefuehle","Wenn die Wut im Bauch brennt","Gefühl: Wut","#Wut",None),
 ("tilda-kleine-eule.html","tier","Eine kleine Eule hilft in der Nacht","Tiergeschichte","#Eule",None),
 ("lernolotl/schule-geschichte-pruefungsangst.html","welt","Wenn vor dem Test der Kopf leer wird","Schule","#Prüfungsangst","Kennst du das Gefühl vor einer Prüfung oder einem schwierigen Moment? Was hilft dir?"),
 ("wolkenkatze.html","gutenacht","Die Wolkenkatze bringt den Schlafwind","Gute Nacht","#Einschlafritual",None),
 ("traurigkeit2.html","gefuehle","Wenn man einen Freund vermisst","Gefühl: Traurigkeit","#Traurigkeit",None),
 ("lena-und-die-wunderwelt.html","serie","7 Abenteuer zum Weiterlesen","Fortsetzung","#Wunderwelt","Was glaubst du, was Lena in der Wunderwelt erlebt?"),
 ("mut2.html","gefuehle","Ganz oben an der Kletterwand","Gefühl: Mut","#Mut",None),
 ("lernolotl/freunde-geschichte-mobbing.html","welt","Wenn andere gemein sind","Freunde","#Mobbing","Wem würdest du vertrauen, wenn jemand gemein zu dir ist?"),
 ("derkleineigel.html","gutenacht","Ein Sternenkissen, das leise flüstert","Gute Nacht","#Igel",None),
 ("frustration1.html","gefuehle","Wenn der Turm immer wieder fällt","Gefühl: Frust","#Frustration",None),
 ("sophie-zauberblume.html","maerchen","Ein Märchen über Mitgefühl","Märchen","#Zauberblume",None),
 ("lernolotl/zuhause-geschichte-bildschirmzeit.html","welt","Wann ist genug genug?","Zuhause","#Bildschirmzeit",None),
 ("eifersucht3.html","gefuehle","Wenn jemand anderes dran ist","Gefühl: Eifersucht","#Eifersucht","Kennst du das Gefühl, wenn jemand anderes zuerst dran ist?"),
 ("lilli-entdeckermaus.html","tier","Eine neugierige Maus auf Entdeckungstour","Tiergeschichte","#Maus",None),
 ("geschichten-ueber-gefuehle.html","hub","Alle Gefühle dürfen da sein","Sammlung","#Gefühlsgeschichten","Welches Gefühl kennst du heute besonders gut?"),
 ("derkleinemondfuchs.html","gutenacht","Wenn der Schlaf verloren geht","Gute Nacht","#Fuchs",None),
 ("lernolotl/zuhause-geschichte-geschwister.html","welt","Warum bekommt er/sie immer mehr?","Zuhause","#Geschwister",None),
 ("einsamkeit2.html","gefuehle","Allein in der Pause","Gefühl: Einsamkeit","#Einsamkeit",None),
 ("max-gluehwuermchen.html","maerchen","Eine Nacht voller Glühwürmchen","Märchen","#Glühwürmchen",None),
 ("geduld2.html","gefuehle","Wenn die Zeit nicht vergehen will","Gefühl: Geduld","#Geduld",None),
 ("lernolotl/ichbinich-geschichte-neinsagen.html","welt","Ich darf meine Grenzen schützen","Ich bin ich","#NeinSagen",None),
 ("derkleinewaschbaer.html","gutenacht","Noch nicht müde? Die leise Nachtuhr","Gute Nacht","#Schlafenszeit",None),
 ("fina-fuchsfreundin.html","tier","Eine Fuchsfreundin hilft gern","Tiergeschichte","#Freundschaft",None),
 ("unsicherheit1.html","gefuehle","Wenn die Worte wackeln","Gefühl: Unsicherheit","#Selbstvertrauen",None),
 ("spiele/teich/index.html","spiel","Ruhige Lernspiele ohne Zeitdruck","Lernspiele","#Lernspiele","Welches Spiel probierst du zuerst?"),
 ("lernolotl/sport-geschichte-2-verlieren.html","welt","Verlieren tut weh – und dann?","Sport","#Verlieren","Hast du schon mal verloren, obwohl du alles richtig gemacht hast? Wie hat sich das angefühlt?"),
 ("wut3.html","gefuehle","Wenn ein Sturm im Kopf tobt","Gefühl: Wut","#Wutanfall",None),
 ("daskleinelichtimflur.html","gutenacht","Wenn die Gedanken nicht still sind","Gute Nacht","#Abendritual",None),
 ("abenteuer-willi.html","serie","Abenteuer in der Tiefsee","Fortsetzung","#Meer","Was glaubst du, findet Willi in der Tiefsee?"),
 ("freude2.html","gefuehle","Das Glück eines langsamen Nachmittags","Gefühl: Freude","#Freude",None),
 ("lernolotl/kita-geschichte-4-planaenderung.html","welt","Wutanfälle bei Überraschungen","Kita","#Routinen",None),
 ("leon-zauberschloss.html","maerchen","Ein Schloss im Nebel","Märchen","#Schloss",None),
 ("mut3.html","gefuehle","Sich trauen, eine Frage zu stellen","Gefühl: Mut","#Selbstbewusstsein","Hast du dich schon einmal getraut, etwas ganz Neues zu fragen?"),
 ("lunaundderfluesterndestern.html","gutenacht","Ein Stern, der leise flüstert","Gute Nacht","#Sterne",None),
 ("lernolotl/schule-geschichte-laerm.html","welt","Reizüberflutung im Klassenzimmer","Schule","#Reizüberflutung","Was hilft dir, wenn es um dich herum zu laut wird?"),
 ("lilo-igelmaedchen.html","tier","Klein, aber mutig","Tiergeschichte","#Igel",None),
 ("dankbarkeit3.html","gefuehle","Ein kleines Danke am Abend","Gefühl: Dankbarkeit","#Dankbarkeit",None),
 ("gute-nacht-geschichten.html","hub","Sanfte Geschichten zum Einschlafen","Sammlung","#Schlafen","Was hilft dir heute Abend beim Ruhigwerden?"),
 ("frustration2.html","gefuehle","Wenn ein Versprechen platzt","Gefühl: Enttäuschung","#Enttäuschung",None),
 ("lernolotl/zuhause-geschichte-eltern-streiten.html","welt","Wenn Erwachsene laut werden","Zuhause","#Familie","Was könntest du tun, wenn es zu Hause laut wird?"),
 ("derkleinedachs.html","gutenacht","Ein leises Licht gegen die Dunkelheit","Gute Nacht","#Dunkelheit",None),
 ("abenteuer-tom.html","serie","Abenteuer rund um den Kindergarten","Fortsetzung","#Kindergarten","Was war dein schönstes Abenteuer im Kindergarten?"),
 ("angst3.html","gefuehle","Der kleine Drache und das große Dunkel","Gefühl: Angst","#Drache",None),
 ("lernolotl/lernolotl-steckbrief.html","hub","Lerne den Lernolotl kennen","Steckbrief","#Axolotl","Was ist deine Superkraft?"),
 ("diekleineschildkroete.html","gutenacht","Wenn die Müdigkeit auf Wanderschaft geht","Gute Nacht","#Schildkröte",None),
 ("angst2.html","gefuehle","Mut, versteckt in einer Muschel","Gefühl: Angst","#Mutmachen",None),
]

L += [
 ("wut2.html","gefuehle","Wenn das Bild kaputtgeht","Gefühl: Wut","#Wut",None),
 ("lernolotl/kita-geschichte-1-morgenkreis.html","welt","Wenn der Morgenkreis zu laut ist","Kita","#Morgenkreis",None),
 ("dasleisezimmer.html","gutenacht","Wenn es abends ganz ruhig wird","Gute Nacht","#Abendruhe",None),
 ("ben-fliegende-koffer.html","maerchen","Ein Koffer, der fliegen kann","Märchen","#Dachboden",None),
 ("traurigkeit1.html","gefuehle","Ein schwerer, grauer Regentag","Gefühl: Traurigkeit","#Traurigkeit",None),
 ("lernolotl/kita-geschichte-3-verabschiedung.html","welt","Abschied am Morgen in der Kita","Eingewöhnung","#Eingewöhnung","Was hilft dir, wenn sich jemand von dir verabschiedet?"),
 ("benny-kleiner-biber.html","tier","Zusammen schafft man mehr","Tiergeschichte","#Biber",None),
 ("mut1.html","gefuehle","Der erste Schritt ist der schwerste","Gefühl: Mut","#Mut",None),
 ("lernolotl/schule-geschichte-1-meldet-sich.html","welt","Sich trauen, laut zu antworten","Schule","#Melden","Wann traust du dich, etwas laut zu sagen?"),
 ("derabendhinterdemfenster.html","gutenacht","Zwischen Wachsein und Schlafen","Gute Nacht","#Abendritual",None),
 ("frustration3.html","gefuehle","Wenn der Ball nicht ins Tor will","Gefühl: Frust","#Fußball",None),
 ("lernolotl/kita-geschichte-5-teilen.html","welt","Wenn das Lieblingsspielzeug weg ist","Kita","#Teilen","Was machst du, wenn jemand dein Lieblingsspielzeug haben will?"),
 ("maerchen.html","hub","Neue Märchen zum Vorlesen","Sammlung","#Märchenstunde","Welches Märchen soll es heute sein?"),
 ("eifersucht1.html","gefuehle","Wenn der beste Freund einen neuen Freund hat","Gefühl: Eifersucht","#Freundschaft",None),
 ("lernolotl/schule-geschichte-3-roter-stift.html","welt","Ein Fehler ist kein Urteil","Schule","#Fehler","Wie fühlst du dich, wenn du einen Fehler gemacht hast?"),
 ("lilli-wolkenwald.html","maerchen","Ein Wald über den Wolken","Märchen","#Wolkenwald",None),
 ("einsamkeit1.html","gefuehle","Ein leiser Platz ganz allein","Gefühl: Einsamkeit","#Einsamkeit",None),
 ("lernolotl/kita-geschichte-6-hallo-sagen.html","welt","Hallo sagen, wenn man schüchtern ist","Kita","#Schüchtern",None),
 ("derkleinebieber.html","gutenacht","Ein Schlaflied vom Fluss","Gute Nacht","#Schlaflied",None),
 ("geduld1.html","gefuehle","Warten am Fluss","Gefühl: Geduld","#Geduld",None),
 ("lernolotl/schule-geschichte-hausaufgaben.html","welt","Hausaufgaben ohne Streit","Schule","#Hausaufgaben","Was hilft dir, wenn die Hausaufgaben schwer sind?"),
 ("momo-waschbaer.html","tier","Eine geheimnisvolle Schatzkiste","Tiergeschichte","#Waschbär",None),
 ("unsicherheit2.html","gefuehle","Wenn man sich schämt","Gefühl: Scham","#Scham",None),
 ("lernolotl/kita-geschichte-7-essen.html","welt","Ich esse das nicht!","Kita","#Essen",None),
 ("alexgrossekleinewelt.html","serie","Große Abenteuer in einer kleinen Welt","Fortsetzung","#Abenteuer","Was würdest du entdecken, wenn du ganz klein wärst?"),
 ("freude1.html","gefuehle","Das Schöne an einem ganz normalen Tag","Gefühl: Freude","#Zufriedenheit",None),
 ("lernolotl/schule-geschichte-konzentration.html","welt","Wenn die Gedanken wandern","Schule","#Konzentration","Was hilft dir, wenn deine Gedanken immer wieder wandern?"),
 ("dasleisetreppenhaus.html","gutenacht","Die Stille im Haus hören","Gute Nacht","#Stille",None),
 ("tim-singenden-steine.html","maerchen","Steine, die singen können","Märchen","#Steine",None),
 ("geduld3.html","gefuehle","Ein Samen braucht Zeit","Gefühl: Geduld","#Garten",None),
 ("lernolotl/kita-geschichte-8-weinen.html","welt","Ich weine und weiß nicht warum","Kita","#Gefühlebenennen",None),
 ("tiergeschichten.html","hub","Abenteuer im Wald und am See","Sammlung","#Waldtiere","Welches Tier wärst du gern für einen Tag?"),
 ("unsicherheit3.html","gefuehle","Wenn das falsche Lied kommt","Gefühl: Scham","#Selbstwert",None),
 ("lernolotl/freunde-geschichte-2-streit.html","welt","Streit und wieder Vertragen","Freunde","#Streit","Wie vertragt ihr euch wieder nach einem Streit?"),
 ("derleereflur.html","gutenacht","Nachts sieht alles anders aus","Gute Nacht","#Nacht",None),
 ("dankbarkeit1.html","gefuehle","Viele kleine Geschenke am Tag","Gefühl: Dankbarkeit","#Dankbarkeit",None),
 ("lernolotl/schule-geschichte-2-pause.html","welt","Wer spielt mit mir?","Schule","#Pause","Wie fragst du, ob du mitspielen darfst?"),
 ("mia-regenbogenfisch.html","maerchen","Strahlen von innen heraus","Märchen","#Fisch",None),
 ("einsamkeit3.html","gefuehle","Ein langes Wochenende allein","Gefühl: Einsamkeit","#Wochenende",None),
 ("lernolotl/freunde-geschichte-4-7-anders.html","welt","Anderssein gemeinsam verstehen","Freunde","#Inklusion",None),
 ("abenteuergeschichten.html","hub","Abenteuer mit Alex, Lena, Tom und Willi","Sammlung","#Abenteuer","Mit wem würdest du gern auf Abenteuerreise gehen?"),
 ("traurigkeit3.html","gefuehle","Ein leises, trauriges Gefühl","Gefühl: Traurigkeit","#Gefühle",None),
 ("lernolotl/zuhause-geschichte-1-routine.html","welt","Wenn der Abend anders läuft","Zuhause","#Routinen","Was hilft dir, wenn am Abend etwas anders ist als sonst?"),
 ("dieleerestarasse.html","gutenacht","Wenn draußen alles still ist","Gute Nacht","#Abend",None),
 ("dankbarkeit2.html","gefuehle","Ein geteilter Apfel","Gefühl: Dankbarkeit","#Teilen",None),
 ("lernolotl/ichbinich-geschichte-perfekt.html","welt","Warum reicht es nie?","Ich bin ich","#Perfektionismus","Musst du immer alles perfekt machen – oder darf etwas auch gut genug sein?"),
 ("freude3.html","gefuehle","Ein warmes Ja-Gefühl","Gefühl: Freude","#Freude",None),
 ("lernolotl/sport-geschichte-1-schwimmen.html","welt","Der erste Tag im Wasser","Sport","#Schwimmen","Was brauchst du, um dich an einem neuen Ort sicher zu fühlen?"),
 ("lernolotls-welt.html","hub","Geschichten aus Kita, Schule und Zuhause","Sammlung","#LernolotlsWelt","Was hast du heute in der Kita oder Schule erlebt?"),
 ("eifersucht2.html","gefuehle","Ein buntes Band und ein großer Neid","Gefühl: Neid","#Neid",None),
]
KAT = {
 "gefuehle": ("Gefühlsgeschichte", "Eine kurze Geschichte über Gefühle zum Vorlesen für Kinder von 3 bis 10 Jahren. Sie zeigt: Dieses Gefühl darf da sein – und es gibt Wege, damit umzugehen.", "#Gefühle #Vorlesegeschichte #Kindergeschichten #Lernolotl"),
 "gutenacht": ("Gute-Nacht-Geschichte", "Eine ruhige Gute-Nacht-Geschichte zum Vorlesen am Abend: wenig Spannung, viel Ruhe, ein sanftes Ende zum Einschlafen.", "#GuteNachtGeschichte #Einschlafen #Vorlesen #Lernolotl"),
 "maerchen": ("Märchen", "Ein neues Märchen zum Vorlesen für Kinder von 3 bis 10 Jahren – mit Zauber, Mut und einem guten Ende.", "#Märchen #Vorlesen #Kindergeschichten #Lernolotl"),
 "tier": ("Tiergeschichte", "Eine Tiergeschichte zum Vorlesen für Kinder von 3 bis 10 Jahren – über Freundschaft, Mut und Hilfsbereitschaft.", "#Tiergeschichten #Vorlesen #Kindergeschichten #Lernolotl"),
 "welt": ("Lernolotls Welt", "Eine Vorlesegeschichte aus Lernolotls Welt für Kita- und Grundschulkinder – mit Gesprächsfragen für Eltern, Erzieherinnen und Lehrkräfte.", "#Vorlesegeschichte #Kita #Grundschule #Lernolotl"),
 "serie": ("Fortsetzungsgeschichte", "Eine Fortsetzungsgeschichte zum Vorlesen: jeden Abend eine Episode, ca. 5–7 Minuten.", "#Fortsetzungsgeschichte #Vorlesen #Abenteuer #Lernolotl"),
 "hub": ("Lernolotl", "Auf lernolotl.de gibt es über 150 kostenlose Vorlesegeschichten für Kinder von 3 bis 10 Jahren – mit Fragen für das Gespräch danach.", "#Vorlesen #Kindergeschichten #Leseförderung #Lernolotl"),
 "spiel": ("Lernspiele", "Kostenlose Lernspiele mit dem Lernolotl: Zahlen, Muster, Wege, Tippen, Memory und Suchspiel – ohne Werbung, ohne Zeitdruck, mit reizarmem Modus.", "#Lernspiele #Grundschule #Vorschule #Lernolotl"),
}
def meta(s, k):
    m = re.search(r'<meta name="%s" content="(.*?)"' % k, s)
    return html.unescape(m.group(1)) if m else ""
def bilder(s, datei):
    basis = os.path.dirname(datei)
    out = []
    for src in re.findall(r'src="([^"]+\.(?:webp|png|jpg))"', s):
        if "lernolotl-ui" in src or "icon" in src: continue
        p = os.path.normpath(os.path.join(basis, src.lstrip("/"))) if not src.startswith("/") else src.lstrip("/")
        if os.path.exists(os.path.join(R, p)) and p not in out: out.append(p)
    return out
def fragen(s):
    i = max(s.find("Mögliche Fragen"), s.find("Nachbesprechung"))
    if i < 0: return []
    seg = s[i:i+4000]
    teile = re.findall(r"<li[^>]*>(.*?)</li>", seg, re.S) or re.split(r"<br\s*/?>", seg.split("</p>",1)[-1])
    q = [re.sub(r"<[^>]+>|\s+", " ", html.unescape(a)).strip(" •") for a in teile]
    return [re.sub(r"^\d+\.\s*", "", a) for a in q if a.endswith("?")]
pins = []
start = dt.date(2026, 12, 23)
for n, (f, kat, unter, abz, tag, fr) in enumerate(L, 1):
    s = open(os.path.join(R, f), encoding="utf-8").read()
    t = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1)).strip()
    name = re.split(r" [-–—|] | — ", t)[0].strip()
    name = re.sub(r"^Episode \d+: ", "", name)
    name = {"Hausaufgaben-Stress? Der Lernolotl zeigt seinen Trick": "Hausaufgaben-Stress"}.get(name, name)
    if fr is None:
        qs = fragen(s)
        du = [q for q in qs if re.search(r"\b(du|dich|dir|dein)\b", q)]
        fr = (du or qs or ["Wie hat dir die Geschichte gefallen?"])[0]
    bl = bilder(s, f)
    if kat == "welt":
        figs = [b for b in bl if "lernolotl-" in b] or ["lernolotl-happy.png"]
        chars = [b for b in bl if "char-" in b]
        bl = [figs[0]] + chars[:1]
    elif kat == "hub" and "steckbrief" in f:
        bl = ["lernolotl-waving.png"]
    elif kat == "spiel":
        bl = ["spiele/teich/bilder/teaser.jpg"]
    elif f == "tiergeschichten.html":
        bl = ["bilder/tiergeschichten/t3.webp"]
    elif not bl:
        bl = ["lernolotl-happy.png"]
    else:
        bl = bl[:1]
    lab, body, tags = KAT[kat]
    link = B + (f[:-len("index.html")] if f.endswith("index.html") else f)
    titel = f"{name} – {lab}" if kat not in ("hub", "spiel") else name
    if kat == "hub" and "steckbrief" in f: titel = "Steckbrief: Wer ist der Lernolotl?"
    if kat == "spiel": titel = "Lernolotls Teich – kostenlose Lernspiele für Kinder"
    if len(titel) > 100: titel = titel[:99]
    beschr = f"{unter}. {body} Kostenlos auf lernolotl.de, ohne Anmeldung. Danach gemeinsam reden, zum Beispiel: „{fr}“"
    pins.append({
        "id": f"GE{n:02d}", "kategorie": kat, "marke": lab, "kopf": name if kat != "spiel" else "Lernolotls Teich",
        "unter": unter, "abzeichen": abz, "bilder": bl, "frage": fr,
        "titel": titel, "beschreibung": beschr, "hashtags": f"{tags} {tag}",
        "link": link, "datum": (start + dt.timedelta(days=n-1)).isoformat(),
    })
json.dump({"_info": "Geschichten-Pins (GE..) für lernolotl.de, gebaut mit scripts/geschichten_pins.py. Ein Pin pro Tag ab 23.12.2026.", "pins": pins},
          open(os.path.join(R, "pins/geschichten_pins.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p in pins: print(p["id"], p["datum"], p["kopf"][:40], "|", p["bilder"], "|", p["frage"][:60])

# ---------------------------------------------------------------- Teil 3 (GE101 ff.): automatisch
# Restliche Geschichten aus Lernolotls Welt und alle Folgen der Fortsetzungsgeschichten,
# abwechselnd, ein Pin pro Tag direkt im Anschluss.
import glob as _glob
KAT_WELT = {"kita": "Kita", "schule": "Schule", "freunde": "Freunde", "zuhause": "Zuhause", "ichbinich": "Ich bin ich", "sport": "Sport"}
SERIEN = [("lenas-wunderwelt-episode*.html", "Lena und die Wunderwelt"), ("willis*.html", "Willi, der Wurm"),
          ("ts1e*.html", "Tom und seine Abenteuer"), ("as1e*.html", "Alex' große kleine Welt")]
benutzt = {p["link"] for p in pins}
def _kopf(titel):
    t = re.split(r" \| ", titel)[0]
    t = re.sub(r"^Episode \d+: ", "", t)
    t = re.sub(r" – (Kita|Schule|Freunde|Zuhause|Sport)-Geschichte \d+.*$", "", t)
    return re.split(r" — | – | - ", t)[0].strip()
def _unter(beschr):
    m = re.search(r"(?:Geschichte|Vorlesegeschichte)(?: für Kinder)? (über|darüber,?) ([^.–—]+)", beschr)
    if m:
        kern = m.group(2).strip()
        t = kern[0].upper() + kern[1:] if m.group(1).startswith("darüber") else "Über " + kern
    else:
        t = re.split(r"[.–—]", beschr)[0]
    while len(t) > 48 and "," in t:
        t = t.rsplit(",", 1)[0]
    if len(t) > 48:
        t = t[:48].rsplit(" ", 1)[0]
    return t.rstrip(" ,")
welt = [f for f in sorted(_glob.glob(os.path.join(R, "lernolotl/*-geschichte-*.html"))) if B + os.path.relpath(f, R) not in benutzt]
folgen = []
for muster, serie in SERIEN:
    dateien = sorted(_glob.glob(os.path.join(R, muster)), key=lambda f: [int(z) for z in re.findall(r"\d+", os.path.basename(f))])
    folgen += [(f, serie) for f in dateien if B + os.path.relpath(f, R) not in benutzt]
reihe = []
for i in range(max(len(welt), len(folgen))):
    if i < len(welt): reihe.append((welt[i], None))
    if i < len(folgen): reihe.append(folgen[i])
n0 = len(pins)
letzter = dt.date.fromisoformat(pins[-1]["datum"])
for k, (f, serie) in enumerate(reihe, 1):
    rel = os.path.relpath(f, R)
    s = open(f, encoding="utf-8").read()
    titel = html.unescape(re.search(r"<title>(.*?)</title>", s, re.S).group(1)).strip()
    beschr = meta(s, "description")
    qs = fragen(s)
    du = [q for q in qs if re.search(r"\b(du|dich|dir|dein)\b", q) and len(q) < 120]
    fr = (du or [q for q in qs if len(q) < 120] or ["Wie hat dir die Geschichte gefallen?"])[0]
    bl = bilder(s, rel)
    if serie:
        nr = re.findall(r"\d+", os.path.basename(f))
        folge = "Staffel %s · Folge %s" % (nr[0], nr[1]) if len(nr) >= 2 else "Folge %s" % nr[0]
        kat, unter, abz, tag = "serie", serie + " · " + folge, folge.split(" · ")[-1], "#Fortsetzung"
        bl = bl[:1] or ["lernolotl-happy.png"]
    else:
        kat = "welt"
        bereich = KAT_WELT.get(os.path.basename(f).split("-")[0], "Lernolotls Welt")
        unter, abz, tag = _unter(beschr), bereich, "#" + bereich.replace(" ", "")
        figs = [b for b in bl if "lernolotl-" in b] or ["lernolotl-happy.png"]
        chars = [b for b in bl if "char-" in b]
        bl = [figs[0]] + chars[:1]
    lab, body, tags = KAT[kat]
    kopf = _kopf(titel)
    pins.append({
        "id": f"GE{n0 + k:03d}" if n0 + k >= 100 else f"GE{n0 + k:02d}", "kategorie": kat, "marke": lab, "kopf": kopf,
        "unter": unter, "abzeichen": abz, "bilder": bl, "frage": fr,
        "titel": (f"{kopf} – {lab}")[:100], "beschreibung": f"{unter}. {body} Kostenlos auf lernolotl.de, ohne Anmeldung. Danach gemeinsam reden, zum Beispiel: „{fr}“",
        "hashtags": f"{tags} {tag}", "link": B + rel, "datum": (letzter + dt.timedelta(days=k)).isoformat(),
    })
json.dump({"_info": "Geschichten-Pins (GE..) für lernolotl.de, gebaut mit scripts/geschichten_pins.py. Ein Pin pro Tag ab 23.12.2026.", "pins": pins},
          open(os.path.join(R, "pins/geschichten_pins.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for p in pins[n0:]: print(p["id"], p["datum"], p["kopf"][:38], "|", p["unter"][:44], "|", p["abzeichen"], "|", p["bilder"], "|", p["frage"][:50])
