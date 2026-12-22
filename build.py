"""Runs every backtest on the bundled airport records, writes results.json and index.html.
Standard library only, no network. Run: python3 build.py"""
import base64
import csv
import datetime as dt
import json
import pathlib
import random
from collections import Counter, defaultdict

import card

ROOT = pathlib.Path(__file__).parent
NAMES = {'VIDP': 'Delhi', 'VILK': 'Lucknow', 'VIAR': 'Amritsar', 'VEBN': 'Varanasi', 'VEPT': 'Patna', 'VIJP': 'Jaipur',
         'VIAG': 'Agra', 'VICG': 'Chandigarh', 'VIDD': 'Delhi Safdarjung', 'VEGY': 'Gaya'}
FOG = card.need(75)                      # 120 m: below this, 75 km/h cannot stop in time
TEST = range(2022, 2026)                 # winters 2022-23 to 2025-26; earlier winters only build the watch table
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


def test1():
    """Must the reading be local? One airport stands in for the road. Rule fixed before the first run."""
    out = []
    for a, b, km in (('VIDP', 'VIJP', 235), ('VILK', 'VEBN', 285), ('VIAR', 'VICG', 200), ('VEBN', 'VILK', 285),
                     ('VEPT', 'VEGY', 90), ('VIAG', 'VIDP', 180), ('VICG', 'VIAR', 200), ('VIDD', 'VIDP', 12)):
        site, far = NOW[a], NOW[b]
        x = [(t, m) for t, m in site.items() if t - HALF in site and t in far]
        fog = [(t, m) for t, m in x if m < FOG]
        row = {'site': NAMES[a], 'feed_from': NAMES[b], 'km': km, 'readings': len(x), 'fog': len(fog)}
        if len(fog) >= 20:
            feed = lambda t: card.post(count(far[t]))
            local = lambda t: card.post(count(site[t - HALF]))
            for key, f in (('feed', feed), ('local', local)):
                u, n = score(x, f)
                ci, nights = interval(fog, f, a + key)
                row.update({key: u, key + '_needless': n, key + '_ci': ci, 'nights': nights})
        out.append(row)
    return out


def paired(s):
    o = NOW[s]
    return [(t, m) for t, m in o.items() if t - HALF in o]


def test2():
    """Against simple flat limits. Added after Test 1 was seen."""
    out = []
    for s in FULL:
        o, x = NOW[s], paired(s)
        row = {'site': NAMES[s], 'readings': len(x), 'fog': sum(m < FOG for _, m in x)}
        for key, f in (('flat60', lambda t: 60), ('flat30', lambda t: 30),
                       ('local', lambda t: card.post(count(o[t - HALF])))):
            row[key], row[key + '_needless'] = score(x, f)
        row['dark'] = sum(t.hour >= 18 or t.hour < 7 for t, m in x if m < FOG) / row['fog']
        row['zero'] = sum(m < 30 for _, m in x) / row['fog']
        out.append(row)
    return out


def misread(s, k, margin, wobble=2):
    """The crew sees dashes out to k x the true distance and miscounts by up to 2."""
    o, x, rnd = NOW[s], paired(s), random.Random(f'{s}{k}{margin}')
    said = {t: card.post(max(0, count(k * o[t - HALF]) + rnd.randint(-wobble, wobble)), margin=margin) for t, _ in x}
    return score(x, said.get)


def test3():
    ks, margins = (.5, 1, 1.3, 1.6), (0, 2, 4, 6)
    return {'day': [{'site': NAMES[s], 'k': {str(k): misread(s, k, 0) for k in ks}} for s in FULL],
            'night': [{'site': NAMES[s], 'margin': {str(m): misread(s, 1.6, m) for m in margins}} for s in FULL]}


def cell(t):
    return f'{t.month}-{int(t.day > 15)}-{t.hour}'


def in_window(t):
    return (12, 15) <= (t.month, t.day) or (t.month, t.day) <= (2, 15)


def simple(t):
    return in_window(t) and (t.hour >= 22 or t.hour < 10)


def risk(o):
    n, k = Counter(map(cell, o)), Counter(cell(t) for t, m in o.items() if m < FOG)
    return {c: k[c] / n[c] for c in n}


def watch(o, on):
    fog = [t for t, m in o.items() if m < FOG]
    return {'hours': sum(map(on, o)) / len(o), 'caught': sum(map(on, fog)) / len(fog) if fog else None}


def test4():
    """When should crews watch? The table is used only where it beat the simple rule by 5 points or more on
    winters 2020-22, using a table made from the winters before those. 2022-26 then scores it."""
    out = []
    for s in FULL + ('VIJP',):
        old = {t: m for t, m in ALL[s].items() if winter(t) < 2022}
        early = risk({t: m for t, m in old.items() if winter(t) < 2020})
        late = {t: m for t, m in old.items() if winter(t) >= 2020}
        table = risk(old)
        pick = (watch(late, lambda t: early.get(cell(t), 0) >= .05)['caught'] or 0) >= watch(late, simple)['caught'] + .05
        o = NOW[s]
        out.append({'site': NAMES[s], 'fog': sum(m < FOG for m in o.values()), 'simple': watch(o, simple),
                    'table': {str(c): watch(o, lambda t: table.get(cell(t), 0) >= c) for c in (.02, .05, .10)},
                    'use_table': pick, 'cells': sorted(c for c, r in table.items() if r >= .05) if pick else []})
    return out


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


def core_window():
    out = {}
    for s in FULL + ('VIJP',):
        w = [m for t, m in NOW[s].items() if in_window(t)]
        out[NAMES[s]] = sum(m < FOG for m in w) / len(w)
    return out


def night_of(code, day, first, last):
    return [[t.strftime('%H:%M'), round(m)] for t, m in sorted(NOW[code].items()) 
            if t.date().isoformat() == day and first <= t.strftime('%H:%M') <= last]


if __name__ == '__main__':
    results = {
        'card': card.rows(), 'stop': card.STOP, 'fog_below_m': FOG,
        'readings': {NAMES[s]: len(o) for s, o in NOW.items()},
        'values': dict(Counter(round(m) for s in FULL for m in NOW[s].values() if m < FOG).most_common()),
        'test1': test1(), 'test2': test2(), 'test3': test3(), 'test4': test4(),
        'core_window': core_window(), 'mathura': night_of('VIDP', '2025-12-16', '00:00', '09:30'), 'exposure': exposure()}
    (ROOT / 'results.json').write_text(json.dumps(results, indent=1))
    template = ROOT / 'page.html'
    if template.exists():
        font = base64.b64encode((ROOT / 'assets/anek.woff2').read_bytes()).decode()
        page = template.read_text().replace('__FONT__', font).replace('__DATA__', json.dumps(results, separators=(',', ':')))
        (ROOT / 'index.html').write_text(page)

    pc = lambda x: '-' if x is None else f'{100 * x:.0f}%'
    print('Test 1  share of fog readings given an unsafe speed (local = same sensor 30 min earlier, best case)')
    for r in results['test1']:
        print(f"  {r['site']:17} feed {r['feed_from']:11}", end=' ')
        print(f"feed {pc(r['feed'])}  local {pc(r['local'])}  n={r['fog']}" if 'local' in r else 'too few fog readings, not scored')
    print('Test 2  flat 60 / flat 30 / local')
    for r in results['test2']:
        print(f"  {r['site']:10} {pc(r['flat60'])} / {pc(r['flat30'])} / {pc(r['local'])}   n={r['fog']}  needless {100*r['local_needless']:.1f}%")
    print('Test 3  no margin, crew sees k x the true distance:', ' '.join(results['test3']['day'][0]['k']))
    for r in results['test3']['day']:
        print(f"  {r['site']:10}", '  '.join(f'{pc(a)}/{100*b:.1f}%' for a, b in r['k'].values()))
    print('        k = 1.6, dashes taken off:', ' '.join(results['test3']['night'][0]['margin']))
    for r in results['test3']['night']:
        print(f"  {r['site']:10}", '  '.join(f'{pc(a)}/{100*b:.1f}%' for a, b in r['margin'].values()))
    print('Test 4  fog caught (hours watched): simple rule | table 0.02 / 0.05 / 0.10')
    for r in results['test4']:
        f = lambda w: f"{pc(w['caught'])} ({pc(w['hours'])})"
        print(f"  {r['site']:10} {f(r['simple'])} | {' / '.join(map(f, r['table'].values()))}  use {'table' if r['use_table'] else 'simple'}")
