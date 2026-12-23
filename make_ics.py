import os
HERE = os.path.dirname(os.path.abspath(__file__))
import runpy, io, contextlib, datetime as dt, re

buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    ns = runpy.run_path(os.path.join(HERE, 'plan.py'))
rows, dk, RACE = ns['rows'], ns['dk'], ns['race']

# ---------- Zoner (foreløbige: FTP 238 W fra testen 9/12, løbetal er gæt indtil 5 km-testen) ----------
W_Z2, W_TEMPO, W_SS, W_RW = "135–175 W", "180–205 W", "210–225 W", "155–170 W"
BIKE_ZONES = (f"Cykelzoner (FTP 238 W, foreløbig – genberegnes efter hver FTP-test): Z2 {W_Z2} · tempo {W_TEMPO} · "
              f"sweet spot {W_SS} · race-watt {W_RW} (65–72 % af FTP). Kadence 85–95 rpm.")
RUN_ZONES = ("Løbezoner (foreløbige indtil 5 km-testen 23/1): Z2 5:40–6:00/km · tempo 5:15–5:30 · "
             "Ironman-pace i træning 6:00–6:15 · racedag, første 10 km af maraton 6:15–6:30.")
LBL = {"tempo": ("tempo", W_TEMPO), "sweet spot": ("sweet spot", W_SS), "race-watt": ("race-watt", W_RW)}

def r5(x): return int(round(x / 5.0)) * 5

# ---------- Ernæring (trappen aftalt 16–17/12) ----------
def fuel_bike(wk, minutes):
    if wk < 3: return None
    if minutes <= 90:
        if wk >= 17 and minutes >= 75:
            return "Vand er nok, men vil du øve ernæringen, så tag 30–40 g kulhydrat i løbet af turen (racedagsproduktet)."
        return "Vand er nok på så kort en tur."
    if wk <= 6:   g = "30–40 g kulhydrat/t"
    elif wk <= 16: g = "60 g kulhydrat/t"
    elif wk <= 24: g = "70 g kulhydrat/t"
    else:         g = "80 g kulhydrat/t (op til 90, hvis maven tåler det)"
    return (f"Mål: {g}. Start efter 15–20' og tag lidt hver 15–20'. Drik 500–750 ml/t (knivspids salt pr. 500 ml). "
            "Billige kilder: sukker i vand (ca. 3 spsk = 40 g pr. 500 ml; fra 60 g/t blandes 2 dele sukker med 1 del maltodextrin), banan, "
            "hvidt brød med marmelade, gels. Brug kun det, du har testet.")

def fuel_run(wk, minutes):
    if wk < 3: return None
    if minutes <= 90:
        return "Vand er nok på så kort et løb."
    if wk <= 6:    g = "20–30 g kulhydrat/t"
    elif wk <= 16: g = "30–40 g kulhydrat/t"
    elif wk <= 24: g = "40–50 g kulhydrat/t"
    else:          g = "50–60 g kulhydrat/t (op til 70, hvis maven tåler det)"
    return (f"Mål: {g}. Tag en gel eller lidt sukkerdrik hver 30–40' fra ca. 40' inde i løbet, med vand. "
            "Øv det, du vil bruge på racedagen – løb er sværere for maven end cykling.")

# ---------- Løb ----------
def run_program(txt, wk, is_act=False):
    P = []
    m = re.match(r"^(\d+) km Z2(?: \+ (\d+) strides)?$", txt)
    if m:
        km, st = int(m.group(1)), m.group(2)
        P.append(f"Rolig løbetur: {km} km i Z2 (5:40–6:00/km). Du skal kunne føre en samtale hele vejen – hold hellere igen end at presse.")
        if st:
            P.append(f"Til sidst {st} strides: ca. 20 sek. glidende acceleration til omkring 5 km-fart (ikke sprint), 60 sek. gang/jog imellem. Skal føles let og afslappet.")
        return P, km * 6
    m = re.match(r"^(\d+) km: (\d+)' tempo$", txt)
    if m:
        km, tm = int(m.group(1)), int(m.group(2))
        P += [f"{km} km i alt.", "Opvarmning: 2–3 km Z2.",
              f"Hovedsæt: {tm}' tempo (5:15–5:30/km) – kontrolleret hårdt, du kan sige korte sætninger.",
              "Resten i Z2, mindst 1 km nedkøling."]
        return P, km * 6
    m = re.match(r"^(\d+) km: (\d+) km Ironman-pace$", txt)
    if m:
        km, ik = int(m.group(1)), int(m.group(2))
        P += [f"{km} km i alt.", "Start: 2 km Z2.",
              f"{ik} km i Ironman-pace (6:00–6:15/km): øv at ramme tempoet jævnt og afslappet – ikke hurtigere.",
              "Resten i Z2 som nedkøling."]
        return P, km * 6
    if txt.startswith("5 km-test"):
        P += ["Mål: din 5 km-tid, som sætter dine løbezoner (tempo og Ironman-pace).",
              "Opvarmning: 10–15' roligt løb + 4 strides.",
              "Test: 5 km så jævnt og hårdt, du kan, på flad rute. Start ikke for hurtigt – de sidste 2 km skal være de hårdeste.",
              "Nedjog: 2 km let (9 km i alt).",
              "Skriv til Claude: tid, gennemsnits- og maxpuls, rute og vejr."]
        return P, 55
    if txt.startswith("10 km-test"):
        P += ["Mål: din 10 km-tid, som tjekker løbezonerne.",
              "Opvarmning: 10–15' roligt løb + 4 strides.",
              "Test: 10 km jævnt og hårdt på flad rute. Start 5–10 sek./km langsommere end din 5 km-pace og hold tempoet.",
              "Nedjog: 2 km let (13 km i alt).",
              "Skriv til Claude: tid, gennemsnits- og maxpuls, rute og vejr."]
        return P, 80
    if txt.startswith("Halvmaraton-test"):
        P += ["Kontrolleret test – ikke et løb: 21,1 km i jævn fart, ca. 10–15 sek./km langsommere end din 10 km-fart.",
              "Brug racedagens sko og tøj, og øv ernæringen (gel eller drik hver 30–40').",
              "Skriv til Claude: tid, pulsudvikling, hvordan maven og benene havde det."]
        return P, 125
    m = re.match(r"^10' jog \+ 15' cykel$", txt)
    if m:
        P += ["10' let jog + 15' let cykel med 3×30 sek. lidt hurtigere for at vække benene. Ikke mere – du skal være frisk i morgen.",
              "Cykel og poser afleveres: tjek athlete guide for tider og regler.",
              "Spis kulhydratrigt (pasta/ris), drik jævnt, tidlig sengetid. Ingen nye produkter."]
        return P, 25
    raise ValueError("Ukendt løbetekst: " + txt)

# ---------- Cykel ----------
def brick_lines(b):
    return [f"Brick: skift hurtigt til løbesko (under 3 min) og løb {b}' i Ironman-pace (6:00–6:15/km) – ikke hurtigere, selv om det føles let. "
            "De første 5' føles benene underlige; det er normalt. Korte, lette skridt."]

def bike_program(txt, wk, is_sun=False, sat_bike=False):
    P = []
    tt = bool(re.search(r"\(TT\)|TT-cykel", txt))
    tm = re.match(r"^(\d+)'", txt)
    total = int(tm.group(1)) if tm else None
    bm = re.search(r"(\d+)' brick", txt)
    brick = int(bm.group(1)) if bm else 0
    extra = []
    if "øv ernæring" in txt: extra.append("Første lange ernæringsøvelse: hold 60 g kulhydrat/t hele turen og noter, hvad maven siger.")
    if "udendørs hvis muligt" in txt: extra.append("Kør udendørs, hvis vejret tillader det (ellers hometrainer). Øv bremsning, sving og at spise på cyklen.")
    if "generalprøve" in txt: extra.append("GENERALPRØVE: kør præcis som på racedagen – samme cykel og udstyr, samme tøj, samme ernæring og tidspunkter, samme morgenmad.")
    aero = " Kør på TT-cyklen i aero-position, så du vænner dig til udstyret." if tt else ""

    # specialtilfælde: løbsuge
    m = re.match(r"^(\d+)' let \+ (\d+)×(\d+)' race-watt$", txt)
    if m:
        t, n, mm = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return [f"{t}' i alt, helt let. {n}×{mm}' race-watt ({W_RW}) med 3' let imellem – bare for at holde følelsen i gang, ikke hårdt."], t, 0, extra
    if "FTP-test" in txt:
        P += ["Mål: din FTP (≈ 95 % af gennemsnitswatten over 20').",
              "Opvarmning (20'): 10' let, 3×1' hurtigt (høj kadence) med 1' let imellem, 5' let.",
              "Test: 20' så hårdt og jævnt, du kan – start kontrolleret, de sidste 5' kan du give alt. Kadence 90–95 rpm, sid ned, ingen sprints.",
              "Nedkøling: 10' let.",
              "Brug samme cykel/hometrainer som 9/12 (fitnesscyklen), så tallene kan sammenlignes.",
              "Skriv til Claude: gennemsnitswatt, gennemsnits- og maxpuls, RPE (1–10) og hvordan benene var."]
        return P, 55, 0, extra
    inter = re.search(r"(\d+)×(\d+)' (tempo|sweet spot|race-watt)", txt)
    drill = re.search(r"(\d+)×(\d+)' (høj )?kadence(?: (\d+))?", txt)
    single = None if inter else re.search(r"(\d+)' race-watt", txt)
    if inter and int(inter.group(2)) >= 45:                      # lange race-watt-blokke (søndag)
        n, mm = int(inter.group(1)), int(inter.group(2))
        rest = total - n * mm - (n - 1) * 10
        first = r5(rest * 0.4); last = rest - first
        P.append(f"{total}' i alt: ca. {first}' Z2 først, derefter {n}×{mm}' race-watt ({W_RW}) med 10' Z2 imellem, og de sidste ca. {last}' Z2.{aero}")
        P.append("Hold watten jævn i blokkene (ikke over 72 % af FTP) – det er her, du træner at holde racetempoet, når du er træt.")
    elif inter:
        n, mm, kd = int(inter.group(1)), int(inter.group(2)), inter.group(3)
        label, watts = LBL[kd]
        wu = 15 if total >= 75 else 10
        rec = 4 if mm <= 12 else 5
        rest = total - (wu + n * mm + (n - 1) * rec + 5)
        if rest < 0:
            wu, rec = 10, 4
            rest = total - (wu + n * mm + (n - 1) * rec + 5)
        assert rest >= 0, (txt, rest)
        P.append(f"{total}' i alt.{aero}")
        P.append(f"Opvarmning: {wu}' Z2 med et par korte stigninger (3×20 sek. hurtigere).")
        P.append(f"Hovedsæt: {n}×{mm}' {label} ({watts}) med {rec}' helt let imellem.")
        P.append(f"Resten (ca. {rest}') og 5' nedkøling i Z2 ({W_Z2})." if rest > 0 else "Nedkøling: 5' let.")
    elif single:
        bmin = int(single.group(1))
        rest = total - bmin
        first = r5(rest * 0.4)
        P.append(f"{total}' i alt: ca. {first}' Z2, derefter {bmin}' race-watt ({W_RW}), og de sidste ca. {rest - first}' Z2.")
        if wk == 19:
            P.append("Kadencetest i race-watt-blokken: 3×15' ved 80 / 90 / 100 rpm på samme watt. Noter puls og hvor let det føles – vi vælger din racekadence ud fra det.")
    elif drill:
        n, mm, high, cad = int(drill.group(1)), int(drill.group(2)), drill.group(3), drill.group(4)
        cadtxt = f"kadence {cad}" if cad else "kadence 100–105"
        P.append(f"{total}' rolig Z2 ({W_Z2}), kadence 85–95 rpm.")
        P.append(f"Drill midt i turen: {n}×{mm}' ved {cadtxt} rpm i let gear og rolig puls, med {mm}' normal kadence imellem.")
    elif re.match(r"^\d+' Z2", txt):
        P.append(f"{total}' rolig Z2 ({W_Z2}), kadence 85–95 rpm. Hold pulsen jævn og undgå at køre for hårdt – turen skal føles let.")
    else:
        raise ValueError("Ukendt cykeltekst: " + txt)
    P += brick_lines(brick) if brick else []
    return P, total, brick, extra

# ---------- Opbyg begivenheder ----------
events = []  # (date, kind, summary, description)
def add(date, kind, summary, desc):
    events.append((date, kind, summary, desc))

def header(i, d, date):
    weeks_left = (RACE - date).days // 7
    s = f"Uge {i} af 38 · {d['phase']} · ca. {dk(d['hours'])} t i alt inkl. svømning (tir/tor med træner)"
    if d['note']: s += f" · {d['note']}"
    if weeks_left > 0: s += f" · {weeks_left} {'uge' if weeks_left == 1 else 'uger'} til Ironman"
    return s

def compose(head, program, fuel=None, zones=None, extra=None, tail=None):
    parts = [head, "", "PROGRAM"] + ["• " + p for p in program]
    if extra:
        parts += [""] + ["➜ " + e for e in extra]
    if fuel:
        parts += ["", "ERNÆRING", fuel]
    if zones:
        parts += ["", "ZONER", zones]
    if tail:
        parts += ["", tail]
    return "\n".join(parts)

TAIL_TEST = "Zonerne i kalenderen er foreløbige – send resultatet til Claude, så opdateres de."

# Startuge (allerede kørt)
add(dt.date(2026,11,28), "run", "Løb: 8 km Z2", "Startuge. Rolig Z2 (5:40–6:00/km).")
add(dt.date(2026,11,29), "bike", "Cykel: 75' Z2", "Startuge. Rolig Z2 på hometrainer.")

def bike_event(i, d, date, txt, is_sun, kind="Cykel", test_done=False):
    head = header(i, d, date)
    prog, total, brick, extra = bike_program(txt, i, is_sun)
    if i == 2:
        prog = [p_ for p_ in prog if not p_.startswith("Brug samme cykel")]
    fuel = fuel_bike(i, total or 60)
    if brick:
        rf = fuel_run(i, brick)
        # brick er kort – ingen ekstra ernæring ud over turens plan
    zones = BIKE_ZONES
    tail = TAIL_TEST if "FTP-test" in txt else None
    if i == 2 and "FTP-test" in txt:
        extra = ["Gennemført 9/12: 250 W i snit, 91 rpm → FTP ≈ 238 W (foreløbigt, trætte ben)."] + extra
    if i == 32 and "FTP-test" in txt:
        extra = ["Kan rykkes til onsdag 14/7, hvis ugen er for presset."] + extra
    return compose(head, prog, fuel if "FTP-test" not in txt else None, zones, extra, tail)

# Flyttede enkeltpas: planlagt dato -> ny dato
MOVED = {
    dt.date(2026, 12, 21): dt.date(2026, 12, 22),   # sprunget over mandag, løbes tirsdag samme dag som svømning
}

for i, d in enumerate(rows, start=1):
    mon = d['mon']
    # mandag – løb
    prog, mins = run_program(d['mon_txt'], i)
    run_day = MOVED.get(mon, mon)
    add(run_day, "run", f"Løb: {d['mon_txt']}",
        compose(header(i, d, run_day), prog, fuel_run(i, mins) if "test" not in d['mon_txt'] else None, RUN_ZONES,
                tail=TAIL_TEST if "test" in d['mon_txt'] else ("Flyttet fra mandag. Løb og svømning samme dag: hold løbet helt roligt." if mon in MOVED else None)))
    # onsdag – cykel
    wed = mon + dt.timedelta(days=2)
    add(wed, "bike", f"Cykel: {d['wed_txt']}", bike_event(i, d, wed, d['wed_txt'], False))
    sat = mon + dt.timedelta(days=5)
    sun = mon + dt.timedelta(days=6)
    if i == 38:
        prog, _ = run_program(d['sat_txt'], i, is_act=True)
        fri = RACE - dt.timedelta(days=1)
        add(fri, "act", f"Aktivering: {d['sat_txt']}", compose(header(i, d, fri), prog))
        race = [
            "Mål: gennemfør, nyd det og hold tilbage i starten. Skøn (dec 2026): ca. 11:50 (spænd 11:20–12:30).",
            "Svømning: forvent ca. 1:15. Start roligt, find gode fødder, tag det ikke for hårdt.",
            f"Cykel: race-watt = 65–68 % af din seneste FTP (nedre halvdel af 65–72 %); kadence 85–95 rpm; hold watten jævn – ingen spurter. "
            "Spis/drik fra de første 15 min.",
            "Løb: de første 10 km i 6:15–6:30/km, selv om det føles for let. Gå gennem depoterne, hvis du har brug for det.",
            "Affald kun i affaldszonerne ved depoterne.",
        ]
        fuel = ("Cykel: 80 g kulhydrat/t (op til 90, hvis trænet) · Løb: 50–60 g/t (op til 70) · drik 500–750 ml/t med salt. "
                "Brug kun produkter, du har trænet med. Medbring dine egne gels.")
        add(RACE, "race", "IRONMAN KALMAR", compose(header(i, d, RACE), race, fuel, None, None,
            "Tjek starttidspunkt og regler i athlete guide."))
    else:
        sk = d.get('sat_kind', 'Løb')
        if i == 4:   # juleaften: svømmehal lukket, lørdagens lange tur løbes torsdag som rolig halvmaraton
            thu = mon + dt.timedelta(days=3)
            add(thu, "run", "Løb: rolig halvmaraton (21,1 km)", compose(
                f"Uge 4 af 38 · {d['phase']} · ca. {dk(d['hours'])} t i alt inkl. tirsdagens svømning · Erstatter svømning (hallen er lukket) og lørdagens løb",
                ["Km 1-5: 6:00-6:10/km. Skal føles for let.",
                 "Km 6-16: 5:50-6:00/km i Z2. Du skal kunne føre en samtale.",
                 "Km 17-21: hold farten. Kun hvis alt føles godt, må du gå ned mod 5:40/km.",
                 "Forventet tid: ca. 2:03-2:07. Det er en lang rolig tur, ikke en test.",
                 "Stop eller gå hjem ved skarp smerte, eller hvis du begynder at halte. Læg gerne ruten, så du kan korte af ved 15 km."],
                "Let morgenmad 1-2 timer før (fx hvidt brød med marmelade). Undervejs 20-30 g kulhydrat/t, fx en banan efter ca. 45 min og sukkervand resten af vejen. Drik lidt hver 20. min.",
                RUN_ZONES, tail="Skriv til Claude: tid, gennemsnitspuls, og hvordan ben og mave havde det."))
            fri4 = mon + dt.timedelta(days=4)
            add(fri4, "bike", "Cykel: 45' helt let (restitution)", compose(
                f"Uge 4 af 38 · {d['phase']} · ca. {dk(d['hours'])} t i alt · Dagen efter halvmaraton",
                ["45' på hometrainer ved 100-135 W, kadence 85-95 rpm. Benene skal føles bedre bagefter end før.",
                 "Meget ømme ben: kør 20-30' eller tag en gåtur i stedet.",
                 "Valgfrit bagefter: 15-20' core og overkrop. Ingen benøvelser."],
                "Vand er nok på så kort en tur."))
            add(sat, "rest", "Hvile", "Helt fri. Drik godt med vand. Den lange tur blev løbet torsdag.")
        elif sk == "Cykel":
            add(sat, "bike", f"Cykel: {d['sat_txt']}", bike_event(i, d, sat, d['sat_txt'], True))
        else:
            prog, mins = run_program(d['sat_txt'], i)
            is_test = "test" in d['sat_txt'].lower()
            add(sat, "run", f"Løb: {d['sat_txt']}",
                compose(header(i, d, sat), prog, None if is_test else fuel_run(i, mins), RUN_ZONES,
                        tail=TAIL_TEST if is_test else None))
        if not d.get('sun_skip'):
            add(sun, "bike", f"Cykel: {d['sun_txt']}", bike_event(i, d, sun, d['sun_txt'], True))

# ---------- Skriv .ics ----------
def esc(s):
    bs = chr(92)
    return (s.replace(bs, bs + bs).replace(";", bs + ";").replace(",", bs + ",").replace("\n", bs + "n"))

def fold(line):
    b = line.encode("utf-8")
    parts = []
    limit = 75
    while len(b) > limit:
        cut = limit
        while (b[cut] & 0xC0) == 0x80:
            cut -= 1
        parts.append(b[:cut].decode("utf-8"))
        b = b[cut:]
        limit = 74
    parts.append(b.decode("utf-8"))
    return ("\r\n ").join(parts)

now = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
L = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Ironman Kalmar 2027//DA", "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
     "X-WR-CALNAME:Ironman Kalmar 2027", "X-WR-TIMEZONE:Europe/Copenhagen",
     "REFRESH-INTERVAL;VALUE=DURATION:PT1H", "X-PUBLISHED-TTL:PT1H"]
for date, kind, summary, desc in sorted(events, key=lambda e: (e[0], e[1])):
    L += ["BEGIN:VEVENT",
          f"UID:ironman-kalmar-{date.isoformat()}-{kind}@ironman-plan",
          f"DTSTAMP:{now}",
          f"DTSTART;VALUE=DATE:{date.strftime('%Y%m%d')}",
          f"DTEND;VALUE=DATE:{(date + dt.timedelta(days=1)).strftime('%Y%m%d')}",
          f"SUMMARY:{esc(summary)}",
          f"DESCRIPTION:{esc(desc)}",
          "TRANSP:TRANSPARENT",
          "END:VEVENT"]
L.append("END:VCALENDAR")
out = "\r\n".join(fold(x) for x in L) + "\r\n"
open(os.path.join(HERE, "ironman.ics"), "w", encoding="utf-8", newline="").write(out)
print("events:", len(events), "first:", min(e[0] for e in events), "last:", max(e[0] for e in events))
import json
json.dump([(e[0].isoformat(), e[1], e[2], e[3]) for e in sorted(events, key=lambda e: (e[0], e[1]))],
          open(os.devnull, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
