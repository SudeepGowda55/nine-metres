"""Runs every backtest on the bundled airport records, writes results.json and index.html.
Standard library only, no network. Run: python3 build.py"""
import base64
import csv
import datetime as dt
import json
import math
import pathlib
import random
import statistics
from collections import defaultdict

import card

ROOT = pathlib.Path(__file__).parent
NAMES = {'VIDP': 'Delhi', 'VILK': 'Lucknow', 'VIAR': 'Amritsar', 'VEBN': 'Varanasi', 'VEPT': 'Patna', 'VIJP': 'Jaipur',
         'VIAG': 'Agra', 'VICG': 'Chandigarh', 'VIDD': 'Delhi Safdarjung', 'VEGY': 'Gaya'}
PLACE = {'VIDP': (28.567, 77.117), 'VILK': (26.761, 80.889), 'VIAR': (31.633, 74.867), 'VEBN': (25.452, 82.859), 'VEPT': (25.591, 85.088),
         'VIJP': (26.824, 75.812), 'VIAG': (27.156, 77.961), 'VICG': (30.677, 76.789), 'VIDD': (28.583, 77.211), 'VEGY': (24.744, 84.951)}
FOG = card.need(75)                      # 120 m: below this, 75 km/h cannot stop in time
TEST = range(2022, 2026)                 # winters 2022-23 to 2025-26
HALF = dt.timedelta(minutes=30)
FULL = ('VIDP', 'VILK', 'VIAR', 'VEBN', 'VEPT')


def winter(t):
    return t.year if t.month > 10 else t.year - 1


def load(code):
    out = {}
    with open(ROOT / 'data' / f'{code}.csv') as f:
        for r in csv.DictReader(f):
            t = dt.datetime.fromisoformat(r['valid'])
            if winter(t) < 2026:                      # the winter still running is left out
                out[t] = float(r['vsby']) * 1609.344  # statute miles to metres
    return out


ALL = {s: load(s) for s in NAMES}
NOW = {s: {t: m for t, m in o.items() if winter(t) in TEST} for s, o in ALL.items()}


def count(m):
    return int(m // card.CYCLE)


def answer(m, **kw):
    """What the card says to a stopped crew that can see exactly m metres."""
    return card.post(count(m), m >= FOG, **kw)


def day(t):
    return 7 <= t.hour < 18


def unsafe(speed, m):
    return card.need(speed) > m


def score(readings, speed_at):
    """Share of fog readings given an unsafe speed; share of clear readings slowed for nothing."""
    fog = [(t, m) for t, m in readings if m < FOG]
    clear = [t for t, m in readings if m >= FOG]
    return (sum(unsafe(speed_at(t), m) for t, m in fog) / len(fog),
            sum(speed_at(t) < 75 for t in clear) / len(clear))


def interval(fog, speed_at, seed):
    """95% interval, resampling whole nights because readings within one night are alike."""
    nights = defaultdict(lambda: [0, 0])
    for t, m in fog:
        n = nights[(t - dt.timedelta(hours=12)).date()]
        n[0] += unsafe(speed_at(t), m)
        n[1] += 1
    v, rnd = list(nights.values()), random.Random(seed)
    s = sorted(sum(a for a, _ in p) / sum(b for _, b in p) for p in (rnd.choices(v, k=len(v)) for _ in range(1000)))
    return [s[25], s[974]], len(v)


def km(a, b):
    """Straight-line distance between two airports."""
    (x, y), (u, v) = (map(math.radians, PLACE[s]) for s in (a, b))
    return round(12742 * math.asin(math.sqrt(math.sin((u - x) / 2) ** 2 + math.cos(x) * math.cos(u) * math.sin((v - y) / 2) ** 2)))


def paired(s):
    o = NOW[s]
    return [(t, m) for t, m in o.items() if t - HALF in o]


def feeds():
    """Would a distant airport feed do? Day and night. Every bundled airport is tried as the feed for every other."""
    out = []
    for a in FULL + ('VIAG', 'VICG'):
        site, x = NOW[a], paired(a)
        local = lambda t: answer(site[t - HALF])
        fog = [(t, m) for t, m in x if m < FOG]
        ci, nights = interval(fog, local, a + 'local')
        row = {'site': NAMES[a], 'fog': len(fog), 'nights': nights, 'local': score(x, local)[0], 'local_ci': ci, 'feeds': [], 'skipped': []}
        for b in sorted((b for b in NAMES if b != a), key=lambda b: km(a, b)):
            y = [(t, m) for t, m in x if t in NOW[b]]
            n = sum(m < FOG for _, m in y)
            if n < 20:
                row['skipped'].append({'from': NAMES[b], 'km': km(a, b), 'fog': n})
            else:
                row['feeds'].append({'from': NAMES[b], 'km': km(a, b), 'fog': n, 'unsafe': score(y, lambda t: answer(NOW[b][t]))[0]})
        u = [f['unsafe'] for f in row['feeds']]
        row.update(best=min(u), median=statistics.median(u), worst=max(u))
        out.append(row)
    return out


def starts(t):
    """The fixed watch: 07:00 to 10:00, 15 December to 15 February."""
    return ((12, 15) <= (t.month, t.day) or (t.month, t.day) <= (2, 15)) and 7 <= t.hour < 10


def watched(o):
    """Times a crew takes a reading: the fixed watch, then on through daylight until the marker is seen."""
    on = set()
    for t in sorted(o):
        if day(t) and (starts(t) or (t - HALF in on and o[t - HALF] < FOG)):
            on.add(t)
    return on


def rules():
    """Daylight readings only, because the card is not used at night. Every rule but the flat limits uses the same
    local reading, 30 minutes old, and leaves 75 posted until the first daylight reading is in. A rule that stops traffic is always scored as safe, so `held` is reported beside it."""
    out = []
    for s in FULL:
        o, on = NOW[s], watched(NOW[s])
        every, x = paired(s), [(t, m) for t, m in paired(s) if day(t)]
        was = lambda t: o[t - HALF]
        run = lambda t: answer(was(t)) if t - HALF in on else 75
        fog = [(t, m) for t, m in x if m < FOG]
        row = {'site': NAMES[s], 'fog': len(fog), 'clear': len(x) - len(fog), 'rules': {}}
        for key, f in (('flat60', lambda t: 60), ('flat30', lambda t: 30),
                       ('halt75', lambda t: 75 if count(was(t)) >= card.dashes(card.HALT_BELOW) else card.HOLD),
                       ('five', lambda t: card.five_speeds(count(was(t)))),
                       ('five_halt', lambda t: card.five_speeds(count(was(t))) if count(was(t)) >= card.dashes(card.HALT_BELOW) else card.HOLD),
                       ('card', lambda t: answer(was(t))), ('middle30', lambda t: min(answer(was(t)), 30) if was(t) < FOG else 75),
                       ('no_halt_rule', lambda t: answer(was(t), halt_rule=False)),
                       ('no_marker', lambda t: card.post(count(was(t)), False)), ('run', run)):
            g = f if key.startswith('flat') else (lambda t: f(t) if day(t - HALF) else 75)
            u, slow = score(x, g)
            row['rules'][key] = {'unsafe': u, 'slowed': slow, 'held': sum(g(t) == card.HOLD for t, _ in fog) / len(fog)}
        row['running'] = score([(t, m) for t, m in x if day(t - HALF)], lambda t: answer(was(t)))[0]      # leaves out 07:00
        ages = {str(n): dt.timedelta(minutes=n) for n in (30, 60, 90, 120)}
        y = [(t, m) for t, m in o.items() if all(t - a in o for a in ages.values())]      # day and night: this tests age, not the card's hours
        row['stale_fog'] = sum(m < FOG for _, m in y)
        row['stale'] = {n: score(y, lambda t: answer(o[t - a]))[0] for n, a in ages.items()}
        allfog = [(t, m) for t, m in every if m < FOG]
        row['dark'] = sum(not day(t) for t, _ in allfog) / len(allfog)
        row['whole'] = {'fog': len(allfog), 'run': score(every, run)[0], 'flat30': score(every, lambda t: 30)[0]}
        # half an hour per reading, four winters, gaps in the record not filled
        hours = lambda ts: sum(1 for _ in ts) / 2 / len(TEST)
        row['watch_hours'] = hours(on)
        row['halt_hours'] = hours(t for t in on if answer(o[t]) == card.HOLD)
        row['near50'] = sum(45 <= m < 50 for _, m in fog) / len(fog)
        row['caught'] = sum(t in on for t, _ in fog) / len(fog)
        out.append(row)
    return out


def misread(s, k, when, wobble=2):
    """The crew sees dashes and the marker out to k x the true distance, and miscounts by up to 2."""
    o, x, rnd = NOW[s], [(t, m) for t, m in paired(s) if when(t) and when(t - HALF)], random.Random(f'{s}{k}')
    said = {t: card.post(max(0, count(k * o[t - HALF]) + rnd.randint(-wobble, wobble)), k * o[t - HALF] >= FOG) for t, _ in x}
    return score(x, said.get)


def misreads():
    return [{'site': NAMES[s], 'day': {str(k): misread(s, k, day) for k in (.5, 1, 1.3, 1.6)},
             'night': {str(k): misread(s, k, lambda t: not day(t)) for k in (1, 1.6)}} for s in FULL]


def exposure():
    """Per calendar day: readings, and readings too short for each limit. Drives the order form."""
    limits = list(range(40, 101, 5))
    out = {}
    for s in ('VIDP', 'VIAG', 'VILK', 'VIAR', 'VEBN', 'VEPT', 'VIJP', 'VICG'):
        days = defaultdict(lambda: [0] * (len(limits) + 1))
        for t, m in NOW[s].items():
            d = days[f'{t.month:02}-{t.day:02}']
            d[0] += 1
            for i, v in enumerate(limits):
                d[i + 1] += unsafe(v, m)
        out[NAMES[s]] = days
    return {'limits': limits, 'days': out}


def night_of(code, day, first, last):
    return [[t.strftime('%H:%M'), round(m)] for t, m in sorted(NOW[code].items()) 
            if t.date().isoformat() == day and first <= t.strftime('%H:%M') <= last]


if __name__ == '__main__':
    results = {
        'stop': card.STOP, 'fog_below_m': FOG, 'halt_below_m': card.HALT_BELOW,
        'readings': {NAMES[s]: len(o) for s, o in NOW.items()}, 'rules': rules(), 'misreads': misreads(), 'feeds': feeds(),
        'mathura': night_of('VIDP', '2025-12-16', '00:00', '09:30'), 'exposure': exposure()}
    (ROOT / 'results.json').write_text(json.dumps(results, indent=1))
    template = ROOT / 'page.html'
    if template.exists():
        font = base64.b64encode((ROOT / 'assets/anek.woff2').read_bytes()).decode()
        page = template.read_text().replace('__FONT__', font).replace('__DATA__', json.dumps(results, separators=(',', ':')))
        (ROOT / 'index.html').write_text(page)

    pc = lambda x: f'{100 * x:.0f}%'
    R = results['rules']
    print('Rules, daylight fog readings: unsafe share / traffic held / clear readings slowed')
    print(' ' * 14, ''.join(f"{r['site']:>17}" for r in R))
    for key in R[0]['rules']:
        print(f'  {key:12}', ''.join(f"{pc(v['unsafe'])}/{pc(v['held'])}/{100 * v['slowed']:.1f}%".rjust(17) for v in (r['rules'][key] for r in R)))
    for mins in R[0]['stale']:
        print(f"  {mins + ' min old':12}", ''.join(pc(r['stale'][mins]).rjust(17) for r in R))
    for key in ('fog', 'clear', 'stale_fog', 'watch_hours', 'halt_hours'):
        print(f'  {key:12}', ''.join(f'{r[key]:.0f}'.rjust(17) for r in R))
    for key in ('running', 'caught', 'near50', 'dark'):
        print(f'  {key:12}', ''.join(pc(r[key]).rjust(17) for r in R))
    print('  day + night ', ''.join(f"{pc(r['whole']['run'])} flat30 {pc(r['whole']['flat30'])}".rjust(17) for r in R))
    print('If the crew sees k x the true distance, counts off by up to 2: unsafe / clear readings slowed')
    for r in results['misreads']:
        print(f"  {r['site']:10}", '  '.join(f'{w} {k}: {pc(a)}/{100 * b:.1f}%' for w in ('day', 'night') for k, (a, b) in r[w].items()))
    print('Airport feed instead of a local reading, day and night: unsafe share')
    for r in results['feeds']:
        n = r['feeds'][0]
        print(f"  {r['site']:10} local {pc(r['local'])} n={r['fog']}  nearest {n['from']} {n['km']} km {pc(n['unsafe'])} n={n['fog']}"
              f"  best {pc(r['best'])}  median {pc(r['median'])}  worst {pc(r['worst'])}  not scored: {[(k['from'], k['fog']) for k in r['skipped']]}")
