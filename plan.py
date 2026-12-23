import datetime as dt, json

start = dt.date(2026, 11, 30)
race = dt.date(2027, 8, 21)   # lørdag

# (mon_km, mon_txt, wed_min, wed_txt, sat_km, sat_txt, sun_min, sun_txt, brick_min, note, phase, swim_min, sat_min_override)
W = []
def w(mon_km, mon_txt, wed_min, wed_txt, sat_km, sat_txt, sun_min, sun_txt, brick, note, phase, swim=120, sat_min=None, mon_min=None, wed_override=None, sat_kind='Løb', sun_skip=False):
    W.append(dict(mon_km=mon_km, mon_txt=mon_txt, wed_min=wed_min, wed_txt=wed_txt, sat_km=sat_km, sat_txt=sat_txt,
                  sun_min=sun_min, sun_txt=sun_txt, brick=brick, note=note, phase=phase, swim=swim, sat_min=sat_min, mon_min=mon_min, sat_kind=sat_kind, sun_skip=sun_skip))

B1, B2, OP, SP, TP = "Basis 1", "Basis 2", "Opbygning", "Specifik", "Taper"
# ---- Basis 1
w(8,  "8 km Z2",                 60, "60' Z2 + 5×1' kadence 100",      11, "11 km Z2", 90,  "90' Z2", 0, "Start. Alt let i Z2", B1)
w(8,  "8 km Z2 + 4 strides",     75, "FTP-test (20')",                 12, "12 km Z2", 105, "105' Z2", 0, "FTP-test onsdag", B1)
w(9,  "9 km Z2",                 75, "75' Z2 + 4×4' høj kadence",      13, "13 km Z2", 120, "120' Z2", 0, "", B1)
w(6,  "6 km Z2",                 60, "60' Z2",                         21.1, "Tor 24/12: rolig halvmaraton; fre 25/12: 45' let cykel; lør hvile", 75,  "75' Z2", 0, "Nedtrapning (jul)", B1, swim=60)
w(9,  "9 km Z2 + 4 strides",     75, "75': 2×10' tempo",               14, "14 km Z2", 135, "135' Z2", 0, "Første tempo på cyklen", B1)
w(9,  "9 km Z2",                 75, "75': 3×10' tempo",               15, "15 km Z2", 150, "150' Z2", 0, "", B1)
w(10, "10 km Z2 + 4 strides",    80, "80': 3×12' tempo",               16, "16 km Z2", 150, "150' Z2 (øv ernæring)", 0, "Start ernæringsøvelse", B1)
w(7,  "7 km Z2",                 70, "FTP-test (20')",                  9, "5 km-test (9 km i alt)", 90, "90' Z2", 0, "Nedtrapning + tests", B1, sat_min=50)
# ---- Basis 2
w(10, "10 km: 15' tempo",        75, "75': 2×15' sweet spot",          16, "16 km Z2", 150, "150' Z2", 0, "", B2)
w(10, "10 km: 20' tempo",        80, "80': 3×12' sweet spot",          17, "17 km Z2", 150, "150' Z2", 0, "", B2)
w(11, "11 km: 25' tempo",        80, "80': 3×15' sweet spot",          18, "18 km Z2", 165, "165' Z2", 0, "", B2)
w(7,  "7 km Z2",                 60, "60' Z2",                         12, "12 km Z2", 90,  "90' Z2", 0, "Nedtrapning", B2)
w(11, "11 km: 25' tempo",        80, "80': 2×20' sweet spot",          18, "18 km Z2", 165, "165' Z2", 0, "", B2)
w(11, "11 km: 25' tempo",        80, "80': 3×15' sweet spot",          20, "20 km Z2", 150, "150' Z2", 0, "", B2)
w(11, "11 km: 30' tempo",        85, "85': 3×15' sweet spot",          18, "18 km Z2", 180, "180' Z2", 0, "", B2)
w(7,  "7 km Z2",                 75, "FTP-test (20')",                 13, "10 km-test (13 km i alt)", 120, "120' Z2", 0, "Nedtrapning + tests", B2, sat_min=70)
# ---- Opbygning
w(12, "12 km: 30' tempo",        90, "90': 3×15' sweet spot",          20, "20 km Z2", 180, "180' Z2 (udendørs hvis muligt)", 0, "Udendørssæson", OP)
w(12, "12 km Z2",                80, "80': 4×12' sweet spot",          22, "22 km Z2", 150, "150' Z2 + 15' brick-løb", 15, "Første brick", OP)
w(12, "12 km: 30' tempo",        90, "90': 3×15' sweet spot",          20, "20 km Z2", 195, "195': 45' race-watt + 15' brick", 15, "Første race-watt-blok", OP)
w(8,  "8 km Z2",                 60, "60' Z2",                         14, "14 km Z2", 120, "120' Z2", 0, "Nedtrapning", OP)
w(12, "12 km: 30' tempo",        90, "90': 3×15' sweet spot",          22, "22 km Z2", 180, "180' Z2 + 15' brick-løb", 15, "", OP)
w(13, "13 km Z2",                80, "80': 4×12' sweet spot",          20, "20 km Z2", 225, "225': 2×45' race-watt + 20' brick", 20, "Cykel-weekend", OP)
w(12, "12 km: 30' tempo",        90, "90': 3×15' sweet spot",          24, "24 km Z2", 180, "180' Z2 + 20' brick-løb", 20, "Løbe-weekend", OP)
w(6,  "6 km Z2",                 75, "FTP-test (20')",                 21, "Halvmaraton-test (kontrolleret)", 120, "120' Z2", 0, "Nedtrapning + tests", OP, sat_min=118)
# ---- Specifik
w(12, "12 km: 6 km Ironman-pace", 80, "80' TT-cykel: 3×15' race-watt", 24, "24 km Z2", 180, "180' Z2", 0, "Løbe-weekend. Eksamenstid: hold de fire nøglepas", SP)
w(12, "12 km Z2",                80, "80': 3×15' race-watt (TT)",     16, "16 km Z2", 225, "225': 2×60' race-watt + 20' brick", 20, "Cykel-weekend", SP)
w(12, "12 km: 6 km Ironman-pace", 80, "80': 3×15' race-watt (TT)",    20, "20 km Z2", 195, "195' Z2 + 20' brick-løb", 20, "", SP)
w(8,  "8 km Z2",                 60, "60' Z2",                         14, "14 km Z2", 150, "150' Z2", 0, "Nedtrapning. Første åbent vand", SP)
# ---- Omlagt: studentertid 24/6–11/7 og 1.–8. august
w(12, "12 km: 8 km Ironman-pace", 90, "90': 3×20' race-watt (TT)",    22, "22 km Z2", 255, "255': 2×60' race-watt + 20' brick", 20, "Kombineret peak før studentertid", SP)
w(12, "12 km: 8 km Ironman-pace", 90, "90': 3×20' race-watt (TT)",    12, "12 km Z2", 120, "120' Z2", 0, "Let fra torsdag 24/6 (student)", SP, swim=90)
w(8,  "8 km Z2",                 75, "75': 3×10' tempo",              12, "12 km Z2", 120, "120' Z2", 0, "Let uge (student)", SP, swim=60)
w(8,  "8 km Z2",                 75, "FTP-test (20')",                12, "12 km Z2", 120, "120' Z2", 0, "Let uge (student) + FTP-test. Kan rykkes til ons 14/7", SP, swim=60)
w(12, "12 km: 6 km Ironman-pace", 90, "90': 3×20' race-watt (TT)",    26, "26 km Z2", 210, "210' Z2 + 20' brick-løb", 20, "Genopbygning og langt løb", SP)
w(12, "12 km Z2",                90, "90': 2×30' race-watt (TT)",     14, "14 km Z2", 330, "330': 3×70' race-watt + 30' brick", 30, "Cykel-peak", SP)
w(12, "12 km: 6 km Ironman-pace", 90, "90': 3×15' race-watt (TT)",     0, "255': 2×60' race-watt + 40' brick-løb (generalprøve)", 255, "Hvile (1/8 er optaget)", 40, "Generalprøve flyttet til lørdag 31/7. Sidste store pas", SP, sat_min=0, sat_kind="Cykel", sun_skip=True)
w(8,  "8 km: 4 km Ironman-pace",  60, "60': 3×10' race-watt",          10, "10 km Z2", 90,  "90' Z2", 0, "Taper 1. Let uge (1.–8. aug)", TP, swim=60)
w(8,  "8 km Z2 + 4 strides",     60, "60': 3×8' race-watt",           12, "12 km Z2", 105, "105': 3×5' race-watt", 0, "Taper 2", TP, swim=100)
w(6,  "6 km Z2 + 4 strides",     40, "40' let + 3×3' race-watt",      0,  "10' jog + 15' cykel", 0, "LØBSDAG", 0, "Løbsuge", TP, swim=50, sat_min=25)

assert len(W) == 38, len(W)

# ---- +20 % søndagsture (aftalt 17/12): kun opbygningsuger fra uge 5; ikke nedtrapning/test, eksamen (25-27), student (30-32), taper; loft 300'
SUN_NEW = {
    5:  (160, "160' Z2"),
    6:  (180, "180' Z2"),
    7:  (180, "180' Z2 (øv ernæring)"),
    9:  (180, "180' Z2"),
    10: (180, "180' Z2"),
    11: (200, "200' Z2"),
    13: (200, "200' Z2"),
    14: (180, "180' Z2"),
    15: (215, "215' Z2"),
    17: (215, "215' Z2 (udendørs hvis muligt)"),
    18: (180, "180' Z2 + 15' brick-løb"),
    19: (235, "235': 45' race-watt + 15' brick"),
    21: (215, "215' Z2 + 15' brick-løb"),
    22: (270, "270': 2×45' race-watt + 20' brick"),
    23: (215, "215' Z2 + 20' brick-løb"),
    29: (300, "300': 2×60' race-watt + 20' brick"),
    33: (250, "250' Z2 + 20' brick-løb"),
}
for wk, (mins, txt) in SUN_NEW.items():
    d_ = W[wk-1]
    assert d_['sun_min'] < mins and not d_['sun_skip'], wk
    d_['sun_min'] = mins
    d_['sun_txt'] = txt

def dk(x, nd=1):
    return f"{x:.{nd}f}".replace(".", ",")

rows = []
for i, d in enumerate(W, start=1):
    mon = start + dt.timedelta(weeks=i-1)
    assert mon.weekday() == 0, (i, mon)
    mon_min = d['mon_min'] if d['mon_min'] else d['mon_km']*5.83
    sat_min = d['sat_min'] if d['sat_min'] is not None else d['sat_km']*6.0
    tot = mon_min + sat_min + d['wed_min'] + d['sun_min'] + d['brick'] + d['swim']
    if i == 4: tot += 45   # ekstra let cykel 25/12
    if i == 38:
        tot = mon_min + d['wed_min'] + 25 + 50   # race week sessions, excl. race
    d['mon'] = mon; d['hours'] = tot/60
    rows.append(d)

# race date check
last_sun = start + dt.timedelta(weeks=37, days=6)
assert last_sun - dt.timedelta(days=1) == race and race.weekday() == 5, (last_sun, race)

# print stats
from collections import defaultdict
ph = defaultdict(list)
for i, d in enumerate(rows, start=1):
    ph[d['phase']].append((i, d['hours']))
for p, v in ph.items():
    hs = [h for _, h in v]
    print(p, "uger", v[0][0], "-", v[-1][0], "min", dk(min(hs)), "max", dk(max(hs)), "snit", dk(sum(hs)/len(hs)))
print("peak weeks:", sorted(((dk(d['hours']), i) for i, d in enumerate(rows, 1)), reverse=True)[:6])
print("sum hours total:", dk(sum(d['hours'] for d in rows)))
# longest runs / rides
print("max long run", max(d['sat_km'] for d in rows), "max ride", max(d['sun_min'] for d in rows))
# week-on-week ramp check (non-down weeks)
prev = None
for i, d in enumerate(rows, 1):
    if prev is not None:
        print(i, dk(d['hours']), "Δ%", round((d['hours']/prev-1)*100))
    prev = d['hours']

MONTHS = {1:"jan",2:"feb",3:"mar",4:"apr",5:"maj",6:"jun",7:"jul",8:"aug",11:"nov",12:"dec"}
def dd(m): return f"{m.day}/{m.month}"

lines = ["| Uge · mandag | Man · løb | Ons · cykel | Lør · løb | Søn · cykel | Timer | Fokus |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
lines.append("| Start · 25/11 | – | I dag: hvile | 8 km Z2 (lør 28/11) | 75' Z2 (søn 29/11) | ca. 3 | Startuge, svømning torsdag |")
for i, d in enumerate(rows, 1):
    sun = d['sun_txt']
    sat = d['sat_txt']
    if i == 38: sat, sun = "Fre 20/8: " + d['sat_txt'] + "; **LØBSDAG lør 21/8**", "–"
    lines.append(f"| {i} · {dd(d['mon'])} | {d['mon_txt']} | {d['wed_txt']} | {sat} | {sun} | {dk(d['hours'])} | {d['phase']}{(' – ' + d['note']) if d['note'] else ''} |")
open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), 'ugeskema.md'), 'w', encoding='utf-8').write("\n".join(lines))
print("\n".join(lines))
