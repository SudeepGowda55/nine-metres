"""Writes docs/idea.html and docs/deck.html. Every measured number comes from results.json. Run build.py first."""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
D = json.loads((HERE.parent / 'results.json').read_text())
pc = lambda x: f'{100 * x:.0f}%'
p1 = lambda x: f'{100 * x:.1f}%'
span = lambda v: f'{100 * min(v):.0f} to {100 * max(v):.0f}%'
R, MIS, FEEDS = D['rules'], D['misreads'], D['feeds']
rule = lambda k, f='unsafe': span([r['rules'][k][f] for r in R])
slow = lambda k: (lambda v: '100%' if min(v) == 1 else f'{100 * min(v):.1f} to {100 * max(v):.1f}%')([r['rules'][k]['slowed'] for r in R])
dark, near50 = span([r['dark'] for r in R]), span([r['near50'] for r in R])
mis = lambda w, k: span([r[w][k][0] for r in MIS])
hours = lambda k, n=1: f"{n * min(r[k] for r in R):.0f} to {n * max(r[k] for r in R):.0f}"
worse = [r['site'] for r in R if r['rules']['run']['unsafe'] > r['rules']['flat30']['unsafe']]
assert all(r['rules']['card']['unsafe'] < r['rules']['halt75']['unsafe'] for r in R)
assert worse == ['Delhi', 'Lucknow', 'Patna'] and all(r['rules']['card']['unsafe'] < min(r['rules'][k]['unsafe'] for k in ('five', 'five_halt')) for r in R)
best, median, worst, nearest = (span([f(r) for r in FEEDS]) for f in (lambda r: r['best'], lambda r: r['median'], lambda r: r['worst'], lambda r: r['feeds'][0]['unsafe']))
running = span([r['running'] for r in R])
local = span([r['local'] for r in FEEDS])
amr = next(r['rules'] for r in R if r['site'] == 'Amritsar')
assert [r['site'] for r in R if r['rules']['run']['unsafe'] > r['rules']['halt75']['unsafe']] == ['Amritsar']
assert all(r['local'] < f['unsafe'] for r in FEEDS for f in r['feeds'])
at430 = dict(D['mathura'])['04:30']

SRC = [
 ('MoRTH, Road Accidents in India 2025, Table 3.8 and Annexure 25', 'morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%202025.pdf'),
 ('IRC:SP:84-2014, Table 2.7, safe stopping distance. The 2019 edition has the same values', 'law.resource.org/pub/in/bis/irc/irc.gov.in.sp.084.2014.pdf'),
 ('IRC:66-1976, Table 1, the 30 km/h stopping distance', 'law.resource.org/pub/in/bis/irc/irc.gov.in.066.1976.pdf'),
 ('IRC:35-2015, clause 4.7.1 and Table 4.4, lane line marks and gaps', 'law.resource.org/pub/in/bis/irc/irc.gov.in.035.2015.pdf'),
 ('Airport visibility: Iowa Environmental Mesonet, Iowa State University. Public domain', 'mesonet.agron.iastate.edu/request/download.phtml'),
 ('UNI, 24 Nov 2026: Yamuna Expressway limit cut to 75 km/h', 'uniindia.com/north-india/admin-up-yamuna-e-way-speed-limit/255691'),
 ('Indian Masterminds, 18 Dec 2025: Yamuna authority to stop vehicles below 50 m', 'indianmasterminds.com/news/yamuna-expressway-fog-safety-vehicle-halt-supreme-court-169113'),
 ('PTI in ThePrint, 18 Nov 2026: UPEIDA limits and the below-50 m rule', 'theprint.in/india/speed-limits-reduced-on-agra-lucknow-expressway-to-prevent-accidents-during-winter-fog-season/3102545'),
 ('PSU Watch, 21 Dec 2026: NHAI fog drive, 30 km/h advice', 'psuwatch.com/newsupdates/nhai-launches-special-safety-drive-on-fog-prone-national-highway-stretches'),
 ('Yamuna Expressway authority: message signs, meteorological system, patrols and control centre', 'yamunaexpresswayauthority.com/About-Us/Infrastructure/yamuna-expressway/provisions'),
 ('IANS in ProKerala, 10 Dec 2023: six patrol vehicles, to be doubled', 'prokerala.com/news/articles/a1486550.html'),
 ('The Federal, 16 Dec 2025: Mathura pile-up', 'thefederal.com/category/news/severe-fog-sparks-deadly-chain-collision-on-yamuna-expressway-several-feared-dead-220906'),
 ('Virginia Transportation Research Council, report 19-R6, Interstate 77', 'vtrc.virginia.gov/media/vtrc/vtrc-pdf/vtrc-pdf/19-R6.pdf'),
 ('Virginia Highway and Transportation Research Council, report 76-R6 (1975), page 4: stripes counted to judge fog on Interstate 64', 'vtrc.virginia.gov/media/vtrc/vtrc-pdf/vtrc-pdf/76-r6.pdf'),
 ('wetter.com: German marker posts, 50 m apart, used to judge fog', 'wetter.com/magazin/nebelschlussleuchte-wann-sie-erlaubt-ist-tempo-50-bussgeld-alle-infos-stvzo-auto-wichtig-achtung_aid_6ad080b1211077aa8601b819.html'),
 ('RoadSetu and Sadak Kavach, public entries on fog speed. READMEs read 23 Dec 2026', 'github.com/meenakshisatpathy20-del/ROADSETU and github.com/ashfaque-rifaye/sadak-kavach'),
 ('TrafficInfraTech, interview with Reshma Desai of Efkon India on the Yamuna Expressway traffic system', 'trafficinfratech.com/article/the-challenges-were-the-ambitious-timelines-reshma-desai'),
 ('PropNewsTime, Aug 2026: Delhi-Meerut variable limit pilot, NHAI and CRRI', 'propnewstime.com/latestnewsstories/MzQzNDk=/delhi-meerut-expressway-to-introduce-india-s-first-variable-speed-limit-system-from-august-15'),
 ('Business Today, 9 Sep 2026: Delhi-Meerut limits set by time of day', 'businesstoday.in/latest/photo/delhi-meerut-expressway-changes-speed-rules-your-limit-now-depends-on-the-time-554003-2026-09-09'),
]
c = lambda *n: '<sup>' + ', '.join(map(str, n)) + '</sup>'
FACE = '''.me td{background:#eefac0}.soft{color:#44596a}@font-face{font-family:Anek;src:url(../assets/anek.woff2);font-weight:100 800;font-stretch:75% 125%}
*{box-sizing:border-box;margin:0}body{font-family:Anek;color:#0a1b28;-webkit-print-color-adjust:exact;font-variant-numeric:tabular-nums}
h1,h2,h3{font-stretch:82%;font-weight:750;line-height:1.04;letter-spacing:-.01em;text-wrap:balance}p,li{text-wrap:pretty}
table{border-collapse:collapse;width:100%}th{text-align:left;font-weight:600;color:#44596a;vertical-align:bottom;line-height:1.15}
.hl{background:linear-gradient(transparent 55%,#c8f400 55% 92%,transparent 92%)}.red{color:#d90416;font-weight:700}'''

assert D['halt_below_m'] == 50 and D['fog_below_m'] == 120
cards = ('<tr><td><b>The marker standing 120 m away</b></td><td>120 m</td><td><b>75, keep the order</b></td></tr>'
         '<tr><td><b>No marker, but six dashes or more</b></td><td>54 m</td><td><b>40</b></td></tr>'
         '<tr><td><b>Five dashes or fewer</b></td><td>50 m not confirmed</td><td class="red">Halt: the operator\'s rule</td></tr>')
RULES = (('flat60', 'Flat 60 all winter'), ('flat30', 'Flat 30 all winter'), ('halt75', '75, and stop traffic below 50 m'), ('five', 'Our first card: five speeds, no halt rule'),
         ('five_halt', 'Our first card with the halt rule'), ('card', '<b>The card, every 30 minutes, all daylight</b>'), ('no_halt_rule', 'The card on a road with no halt rule'),
         ('no_marker', 'The card with no 120 m marker'), ('run', '<b>The card in its watch hours, 75 otherwise</b>'))
held = lambda x: f"{pc(x['unsafe'])} <span class=\"soft\">({pc(x['held'])})</span>"
sites = ''.join(f"<th>{r['site']}</th>" for r in R)
cells = lambda k: ''.join(f"<td>{held(r['rules'][k])}</td>" for r in R)
table = lambda keys: f'<table><thead><tr><th>Rule: unsafe (stopped)</th>{sites}<th>Clear readings slowed</th></tr></thead><tbody>' + ''.join(
    f"<tr{' class=me' if k in ('card', 'run') else ''}><td>{t}</td>{cells(k)}<td>{slow(k)}</td></tr>" for k, t in RULES if k in keys) + '</tbody></table>'
stale = f'<table><thead><tr><th>Age of the reading</th>{sites}</tr></thead><tbody>' + ''.join(
    f"<tr><td>{k} minutes</td>" + ''.join(f"<td>{pc(r['stale'][k])}</td>" for r in R) + '</tr>' for k in ('30', '60', '90', '120')) + '</tbody></table>'

idea = f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>Nine Metres: idea document</title><style>{FACE}
@page{{size:A4;margin:12mm 17mm 11mm}}body{{font-size:10.1pt;line-height:1.3}}h1{{font-size:31pt}}h2{{font-size:15.5pt;margin:7pt 0 3pt;padding-top:4pt;break-after:avoid}}
p+p,ul,ul+p{{margin-top:5pt}}td,.nw{{white-space:nowrap}}ul{{padding-left:14pt}}li+li{{margin-top:2pt}}sup{{font-size:7pt;color:#44596a;line-height:0}}
table{{font-size:9.7pt;margin:7pt 0;break-inside:avoid}}th,td{{padding:2.6pt 8pt 1.8pt 0;border-bottom:.6pt solid #c9d7e0}}
.top{{font-size:12.5pt;margin:5pt 0 9pt;max-width:150mm}}.meta{{color:#44596a}}img{{width:100%;display:block;margin:8pt 0 3pt}}.cap{{font-size:8.8pt;color:#44596a}}
.src{{font-size:7.9pt;line-height:1.22;padding-left:15pt}}.src li+li{{margin-top:1pt}}.src span{{color:#44596a;overflow-wrap:anywhere}}.box{{background:#0a1b28;color:#fff;padding:8pt 11pt 6pt;margin:8pt 0;break-inside:avoid}}</style>
<h1>Nine Metres</h1><p class="top">A printed card that lets a stopped patrol crew check fog against the 50 metre halt rule and the speed limit, by counting lane dashes to six. No sensor and no phone app.</p>
<p class="meta">Road Safety Innovation Challenge and Hackathon 2027, IIT Madras. Entrant: Sudeep Gowda (team Matcrypt, solo).</p>

<h2>Theme</h2><p>Safer Speeds on Rural Roads and Highways: speed management in daylight fog, with the crews and signs already on the road.</p>

<h2>Problem definition</h2>
<p>Fog and mist crashes killed 17,015 people in India in 2025, up 12.6% from 15,115 in 2024. There were 37,513 such crashes. Uttar Pradesh alone had 9,184 crashes and 5,066 deaths.{c(1)}</p>
<p>Fog changes by the hour. The limit does not. The Yamuna Expressway limit falls from 100 to 75 km/h on 25 November 2026 and stays there until 15 February 2027.{c(6)} At 75 km/h a vehicle needs about 120 metres to stop, interpolated from the Indian Roads Congress (IRC) table.{c(2)} If the driver can see 45 metres, 75 is far too fast. On a clear afternoon it may be slower than it needs to be.</p>
<p>Authorities already have a rule for the worst fog. The Yamuna authority was reported in December 2025 as stopping vehicles when visibility falls below 50 metres. UPEIDA announced the same in November 2026, with police convoys as the other option.{c(7, 8)} NHAI now advises 30 km/h in low visibility.{c(9)} <b>None of the reports we read describes how a crew on the road is meant to check 50 metres.</b> We did not find the official order texts, and we do not know if the Yamuna rule applies again this winter.</p>

<h2>Road users and place</h2>
<p>Bus passengers, truck crews and car occupants on the Yamuna Expressway, Greater Noida to Agra, in December and January fog. The first users are the patrol crews and control room of the operator, Jaypee Infratech, and the authority, YEIDA. UPEIDA expressways, NHAI project directors and district road safety committees come next.</p>
<p>The expressway already has message signs that show weather and speed warnings, 24-hour patrol vehicles with mobile radio, and a central control centre.{c(10)} <b>It is not blind either.</b> The authority lists a meteorological system beside the signs,{c(10)} and the firm behind the traffic system says "MET provides environmental data to the control centre".{c(17)} We do not know if it reports visibility in metres, how many points it covers or if it still works. Districts also act on Meteorological Department fog warnings.{c(7)} The card is for the road between such stations, for checking them, and for highways that have none.</p>

<h2>Proposed solution</h2>
<img src="img/road-crop.jpg" style="width:80mm"><p class="cap">The working page. A drawn road, for illustration: six whole dashes counted past the nearest, so at least 54 metres seen, and no marker in view. The card says 40.</p>
<p>IRC standard lane lines are a 3 metre mark and a 6 metre gap, so dashes repeat every nine metres.{c(4)} The road is its own ruler. The crew stops at a surveyed counting bay, looks for a marker 120 metres ahead, counts dashes to six if it cannot see it, and calls the control room, which changes the sign.</p>
<table><thead><tr><th>What the stopped crew can see</th><th>Seen, at least</th><th>What to post, km/h</th></tr></thead><tbody>{cards}</tbody></table>
<ul><li><b>Skip the nearest dash.</b> If you count it, six dashes can mean only 48 metres. If you skip it, six whole dashes always mean at least 54.</li>
<li><b>Count only when stopped.</b> At 40 km/h a vehicle passes more than one dash a second, so a moving crew can count too many.</li>
<li><b>Each bay needs a marker.</b> Without one the card can still call 40 or a halt, but it never keeps the full limit, so every clear reading taken there is slowed to 40.</li>
<li><b>Why count, if there is a marker?</b> Two posts, at 50 and 120 metres, would do the same job at a surveyed bay. The dashes are the half that is already on the road.</li>
<li><b>Measure first.</b> Nine metres is a standard, not a survey of this road. In clear weather, crews count dashes between two distance stones at each bay and correct the card.</li>
<li><b>Daylight only.</b> At night the standing limit and the operator's own fog procedure apply.</li></ul>
<p>The proof of concept is one web page that works offline. It draws the road, produces a draft amended order, the card in English and Hindi and a watch roster for any road, and shows every test below, failures included. For a road with no halt rule, it prints a version with a 30 km/h row.</p>

<h2>Novelty</h2>
<p><b>What we add, as far as we found:</b> an Indian card that ties IRC dashes to IRC stopping distances and to the reported 50 metre halt rule, a skip-the-nearest rule so a stopped crew does not overstate the distance, and a draft order that puts it to work. This rests on web searches, not a systematic review. Judging fog by road markings is not new. A 1975 Virginia report judged fog on Interstate 64 by counting visible centreline stripes by day and reflective roadside posts at night.{c(14)} Germans use marker posts 50 metres apart.{c(15)}</p>
<p><b>Against the closest entry, RoadSetu, our difference is a way for the person reporting to get the metres, by counting dashes, with no phone.</b> It is a narrow difference: RoadSetu already does much of this. In that public entry, drivers say how far they can see, and roadside posts text it in metres from a basic phone. It turns reported metres into a speed that stops within sight, and below 50 metres it holds traffic with a convoy once a person approves. Sadak Kavach gives a live safe speed from cameras, roadside nodes and forecasts. Both already publish airport comparisons for the Mathura night.{c(16)}</p>
<p>NHAI and CRRI also started a variable speed limit pilot on the Delhi-Meerut Expressway in August 2026, with electronic signs. One report says it responds to congestion, weather and traffic flow.{c(18)} Another describes limits set by time of day.{c(19)} Ours needs no gantry and is set by fog distance.</p>

<h2>Road safety impact</h2>
<p>If a driver cannot stop within the distance they can see, they hit what is ahead. The card links the posted speed to that distance. We make no estimate of lives saved, because nothing here measures it.</p>
<p>The closest published evidence is mixed. On Interstate 77 in Virginia, limits tied to measured fog came with a fall in the southbound low-visibility crash rate from 854.1 to 366.8 per 100 million vehicle miles. That system used sensors and electronic signs, had 11 months of after data and two fog crashes, and its authors call the result preliminary. They also saw little response from drivers in very dense fog. The same report lists a California advisory system with a 242% rise in fog crashes in one study area.{c(13)}</p>

<h2>Evidence and feasibility</h2>
<p><b>Read every 30 minutes in daylight, the card is safer than the halt rule alone at all five sites, and it slows {slow('card')} of clear readings, against 100% for a flat 30.</b> That is a replay of airport records, not a test of people counting. We replayed four winters of airport visibility records, November to February, 2022-23 to 2025-26.{c(5)} An airport stands in for the road. A fog reading is one below 120 metres, so by definition today's 75 is unsafe in every one. Unsafe means the posted speed needs more road than there was. The local reading is the same airport sensor 30 minutes earlier. <b>That is the best case for a crew, and it is not a dash count.</b> We chose the three answers and the watch hours after seeing these same winters, so none of this is a fresh test.</p>
<p><b>Against simpler rules.</b> Daylight fog readings: {', '.join(f"{r['site']} {r['fog']}" for r in R)}. In brackets is the share where the rule stops traffic. Stopping always scores as safe, so read the two together. No reading comes before 07:00, so 75 stays up for the first half hour of a foggy morning. From 07:30, with a reading every 30 minutes, the unsafe share is {running}.</p>
{table(('flat30', 'halt75', 'five', 'five_halt', 'card', 'no_marker', 'run'))}
<ul><li><b>Read every 30 minutes, the card is safer than the reported halt rule alone at every site.</b> With 75 above 50 metres, {rule('halt75')} stay unsafe. With the card, {rule('card')} do. In its watch hours only, it falls behind at Amritsar: {pc(amr['run']['unsafe'])} against {pc(amr['halt75']['unsafe'])}.</li>
<li><b>Three answers were slightly safer than our first card's five speeds at every site,</b> so we dropped the first card. The price is that lighter fog gets 40 where the old card allowed 50 or 60.</li>
<li><b>In its watch hours only, the card is less safe by day than a flat 30 at {', '.join(worse[:-1])} and {worse[-1]}.</b> Count day and night together and it leaves {span([r['whole']['run'] for r in R])} unsafe, against {span([r['whole']['flat30'] for r in R])} for a flat 30. What the card wins is not slowing the whole winter.</li>
<li><b>It stops a lot of traffic:</b> {hours('halt_hours')} hours a winter inside the watch. {near50} of these fog readings are 48 metres, two metres under the halt line, so that figure depends heavily on the line.</li>
<li><b>The 40 rests on the IRC distance, not on this test.</b> Posting 30 in the middle row scores the same.</li></ul>
<p><b>How old can a reading be?</b> Unsafe share, day and night, because this tests the reading and not the card's hours.</p>
{stale}
<p><b>A local reading was safer than every distant airport feed we tried.</b> We fed the same card from every other bundled airport, 95 kilometres away or more, for seven sites, day and night. The best feed for each site left {best} of fog readings unsafe, the median feed {median} and the worst {worst}. The local reading left {local}. This shows only that the reading must be local. A visibility sensor beside the road would pass the same test, and would also work at night and between patrols. <b>Where an authority can buy and maintain one, it is the better choice.</b></p>
<p><b>The Mathura night.</b> At least 13 people died in a pile-up near milestone 127 at about 4:30 am on 16 December 2025, in dense fog.{c(12)} Delhi airport recorded {at430:,} metres at that time. It was night, so version one of this card would not have been in use.</p>
<p><b>Feasible now:</b> printed cards, existing patrols, existing signs. The code needs only Python 3, and one command repeats every measured number: <b>python3 build.py</b>.</p>

<h2>Where it fails</h2>
<div class="box"><b>Nobody has yet tested a person counting dashes in real fog for this project.</b> Software cannot settle it. It is the first job of the pilot.</div>
<ul><li><b>Night.</b> {dark} of fog readings fall between 18:00 and 07:00, when the card is not used. Bright paint may be visible further than a dark vehicle. If night readings ran 1.6 times too far, {mis('night', '1.6')} of night fog readings would get an unsafe speed. The 1.6 is an assumption. A lower limit at night is the obvious partner for the card, and that is the authority's choice.</li>
<li><b>Daylight counts that read too far.</b> At 1.3 times the true distance, {mis('day', '1.3')} of daylight fog readings get an unsafe speed.</li>
<li><b>A moving vehicle.</b> The count can read high. The rule holds only for a stopped crew.</li>
<li><b>Rain, faded or unmarked rural roads, ramps and junctions.</b> The card does not apply. It is for fog on marked, divided highways.</li>
<li><b>Fast changes.</b> Fog thickens between readings, and fog between two counting bays is missed.</li>
<li><b>Coarse data.</b> Airport readings cluster at 0, 48 and 97 metres, which hides small miscounts. This is not proof that miscounts are harmless.</li>
<li><b>Drivers may ignore the sign.</b> The card sets a better number. It does not enforce it.</li></ul>

<h2>Who runs it after the pilot, and what it takes</h2>
<p>Each October one person regenerates the order, card and roster, and crews check every bay. The watch is 07:00 to 10:00 from 15 December to 15 February, and it runs on through daylight until the marker is seen. The control room changes the sign.</p>
<p><b>Patrols cannot cover the whole road.</b> It is about 165 km, or 330 km for both sides. At 40 km/h, six vehicles need about 83 minutes for one pass and twelve need about 41, before any stop or crash duty. Six is the number reported in 2023, with orders to double it.{c(11)}</p>
<p><b>Pilot: about 15 km around the Mathura section, both sides.</b> Two vehicles share the 30 km loop. That is about 23 minutes of driving at 40 km/h in each half hour, which leaves about 7 for stops, or three two-minute stops a vehicle. That is six bays. In thick fog they will be slower, so the pilot logs the real interval. Two people ride in each vehicle: one drives, one counts. The watch ran {hours('watch_hours')} hours a winter in our replay, so about {round(4 * min(r['watch_hours'] for r in R), -1):.0f} to {round(4 * max(r['watch_hours'] for r in R), -1):.0f} person-hours.</p>
<p><b>Things needed:</b> a surveyed safe stopping place and a 120 metre marker for each bay, printing, flip boards where there is no electronic sign, and lane paint upkeep. We quote no rupee figure, because we have no sourced one.</p>
<p><b>What the pilot must answer.</b> Crews compare each reading with a measured distance or a visibility meter, by day and at night. At night they also try counting reflective roadside posts, as in Virginia. If daylight counts read too far, the card stops there.</p>

<h2>Sources, data and tools</h2>
<ol class="src">{''.join(f'<li>{t}. <span>{u}</span></li>' for t, u in SRC)}</ol>
<p class="cap" style="margin-top:5pt">Code: Python 3 standard library and plain web code, with no other libraries. Typeface: Anek by Ek Type, SIL Open Font License. An AI assistant did most of the research, code and drafting, under the entrant's direction. The product itself uses no AI model. No road authority, standards body or institute has endorsed this work. No native reader has yet checked the Hindi card.</p></html>'''

W, L = 1120, 150
X = lambda v: L + v * (W - L - 30)
plot = ''.join(f'<line x1="{X(v)}" x2="{X(v)}" y1="0" y2="300" stroke="#d3dfe7"/><text x="{X(v)}" y="324" text-anchor="middle" font-size="18">{pc(v)}</text>' for v in (0, .25, .5, .75, 1))
for i, r in enumerate(FEEDS):
    y = 22 + i * 43
    plot += f'<text x="0" y="{y + 7}" font-size="22" font-weight="600">{r["site"]}</text>'
    plot += ''.join(f'<circle cx="{X(f["unsafe"])}" cy="{y + 7}" r="7" fill="#fff" stroke="#d9480f" stroke-width="2.5"/>' for f in r['feeds'][1:])
    a, b = r['local_ci']
    plot += f'<circle cx="{X(r["feeds"][0]["unsafe"])}" cy="{y + 7}" r="8" fill="#d9480f" stroke="#fff" stroke-width="2"/>'
    plot += f'<line x1="{X(a)}" x2="{X(b)}" y1="{y - 7}" y2="{y - 7}" stroke="#1257d6" stroke-width="3" opacity=".45"/><circle cx="{X(r["local"])}" cy="{y - 7}" r="8" fill="#1257d6" stroke="#fff" stroke-width="2"/>'

m = lambda v: 10 + v * 8.2
strip = '<svg viewBox="0 0 1136 214" width="1136" style="margin-top:auto;margin-bottom:34px"><rect width="1136" height="70" rx="8" fill="#22394a"/>'
strip += ''.join(f'<rect x="{m(4.5 + 9 * i)}" y="30" width="{3 * 8.2}" height="10" fill="{"#fff" if i == 0 else "#c8f400" if i < 7 else "#7d93a3"}"/>' for i in range(0, 14))
strip += f'<rect x="{m(62)}" width="{1136 - m(62)}" height="70" rx="8" fill="#dbe8f0" opacity=".93"/><text x="{m(62) + 22}" y="44" font-size="24" fill="#0a1b28">fog: six whole dashes past the nearest, so at least 54 m</text>'
for y, d, col, t in ((104, 120, '#ff5a5f', '75 needs 120 m'), (150, 45, '#c8f400', '40 km/h needs 45 m to stop')):
    strip += f'<rect x="{m(0)}" y="{y}" width="{d * 8.2}" height="9" rx="4.5" fill="{col}"/><text x="{m(d) + 14 if d < 100 else m(d) - 2}" y="{y + 12 if d < 100 else y - 12}" text-anchor="{"start" if d < 100 else "end"}" font-size="23" fill="#eef6fb">{t}</text>'
strip += '</svg>'

deck = f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>Nine Metres: deck</title><style>{FACE}
@page{{size:1280px 720px;margin:0}}body{{font-size:25px;line-height:1.36}}
section{{width:1280px;height:720px;padding:58px 72px 40px;position:relative;overflow:hidden;break-after:page;background:#f1f6f9;display:flex;flex-direction:column}}section:last-child{{break-after:auto}}
h1{{font-size:60px;margin-bottom:26px}}.dark{{background:#0a1b28;color:#eef6fb}}.dark .soft{{color:#a9bccb}}.soft{{color:#44596a}}
.foot{{position:absolute;left:72px;right:72px;bottom:24px;font-size:15.5px;color:#5a6f7f;line-height:1.25}}.dark .foot{{color:#93a8b7}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:52px}}p+p,li+li{{margin-top:13px}}ul{{padding-left:22px}}
th{{font-size:19px}}.dark th{{color:#a9bccb}}th,td{{padding:9px 16px 6px 0;border-bottom:1px solid #c9d7e0}}.dark th,.dark td{{border-color:#33495a}}
.huge{{font-size:190px;font-weight:750;font-stretch:80%;line-height:.86;letter-spacing:-.02em;color:#c8f400}}.key{{display:flex;gap:30px;font-size:21px;margin:-8px 0 14px}}.key i{{display:inline-block;width:15px;height:15px;border-radius:50%;margin-right:9px}}</style>
<section><h1>What is new: a 50 metre fog check that a patrol can make with the road itself</h1><div class="two" style="grid-template-columns:1.02fr 1fr;font-size:23px"><img src="img/road-fog.jpg" style="width:100%;border-radius:10px"><div>
<p><b class="hl">New, as far as we found:</b> an Indian card that ties IRC lane dashes to IRC stopping distances and the reported 50 metre halt rule, a skip-the-nearest rule for a stopped crew, and a draft order that puts it to work.</p>
<p><b>Not new:</b> judging fog by road markings. A 1975 Virginia report counted stripes on Interstate 64. RoadSetu, another public entry, already turns reported metres into a speed and holds traffic below 50.</p>
<p class="soft">This rests on web searches, not a systematic review.</p></div></div>
<div class="foot">Nine Metres. Theme: Safer Speeds on Rural Roads and Highways. Entrant: Sudeep Gowda (team Matcrypt, solo). No sensor and no phone app. Version one is for daylight only.</div></section>

<section class="dark"><h1>The reported rule is to stop below 50 metres. We found no published way for a crew to check it.</h1><div class="two" style="margin-bottom:16px"><div><p>The Yamuna Expressway authority was reported in December 2025 as stopping vehicles when fog cuts visibility below 50 metres. UPEIDA announced the same in November 2026. We do not know if the Yamuna rule applies again this winter.</p><p>None of the reports we read says how a crew should check 50 metres.</p></div>
<div><p>The posted limit is one number for the season: 75 km/h, which needs about <b style="color:#c8f400">120 metres</b> to stop.</p><p>The expressway does list a meteorological system. We do not know if it reports visibility in metres or still works. The card is for the road between stations, and for roads with none.</p></div></div>{strip}
<div class="foot">Indian Masterminds, 18 Dec 2025. PTI in ThePrint, 18 Nov 2026. UNI, 24 Nov 2026. IRC:SP:84 Table 2.7, interpolated. Expressway authority, provisions page. We have press reports, not the order texts.</div></section>

<section class="dark"><h1>Fog and mist crashes killed 17,015 in India in 2025</h1><div class="two" style="align-items:center;margin-top:70px"><div class="huge">17,015</div><div><p>Up 12.6% from 15,115 in 2024, in 37,513 crashes.</p><p>Uttar Pradesh alone: 5,066 deaths in 9,184 crashes.</p><p>First place to use it: the Yamuna Expressway, for bus passengers, truck crews and car occupants in winter fog.</p></div></div>
<div class="foot">Ministry of Road Transport and Highways, Road Accidents in India 2025, Table 3.8 and Annexure 25.</div></section>

<section><h1>The card: one look, one count to six, three answers</h1><table style="font-size:27px"><thead><tr><th>What the stopped crew can see</th><th>Seen, at least</th><th>What to post, km/h</th></tr></thead><tbody>{cards}</tbody></table>
<div class="two" style="margin-top:30px;font-size:23px"><ul><li><b>Skip the nearest dash.</b> Counting it can overstate the distance by up to 6 metres.</li><li><b>Count only when stopped.</b> At 40 km/h a vehicle passes more than one dash a second.</li></ul><ul><li><b>Each bay needs a 120 m marker.</b> Without one, every clear reading there is slowed to 40.</li><li><b>Measure the cycle first.</b> Nine metres is the IRC standard, not a survey of this road.</li></ul></div>
<div class="foot">IRC:35-2015 clause 4.7.1: 3 m mark, 6 m gap. IRC:SP:84 Table 2.7: stopping distances. For a road with no halt rule, the web page prints a version with a 30 km/h row.</div></section>

<section><h1 style="font-size:44px;margin-bottom:14px">In a daylight replay of airport fog, read every 30 minutes, the card was safer than the halt rule alone at all five sites</h1><div style="font-size:20.5px;line-height:1.25">{table(('flat30', 'halt75', 'five_halt', 'card', 'no_marker', 'run'))}</div>
<p style="margin-top:10px;font-size:19.5px;line-height:1.3">It slows {slow('card')} of clear readings, against 100% for a flat 30, so it does not slow the whole winter. Against that flat 30 its safety is mixed, and it stops a lot of traffic: {rule('card', 'held')} of these fog readings. <b class="red">In its watch hours only, the card is less safe by day than a flat 30 at {', '.join(worse[:-1])} and {worse[-1]}, and than the halt rule read all day at Amritsar.</b> No reading comes before 07:00, so 75 stays up for the first half hour. From 07:30 the unsafe share is {running}.</p>
<div class="foot">Daylight fog readings in airport records, four winters. First figure: share given an unsafe speed. In brackets: share where the rule stops traffic, which always scores as safe. Reading: same airport sensor 30 minutes earlier, the best case for a crew. Not a test of dash counting, and not a fresh test: we chose the card after seeing these winters.</div></section>

<section><h1 style="font-size:52px">A local reading was safer than every distant airport feed we tried</h1><div class="key"><span><i style="background:#1257d6"></i>Local reading, 30 minutes old</span><span><i style="background:#d9480f"></i>Nearest airport that could be scored</span><span><i style="background:#fff;border:2.5px solid #d9480f"></i>Every other airport</span></div>
<svg viewBox="0 0 {W} 330" width="1010">{plot}</svg><p style="font-size:21px;margin-top:4px">Share of fog readings given an unsafe speed, day and night. This shows only that the reading must be local. <b>A visibility sensor beside the road would pass too, and would also work at night. Where an authority can buy and maintain one, it is the better choice.</b></p>
<div class="foot">Our replay of airport records, November to February, 2022-23 to 2025-26. Feeds are 95 km away or more. Blue lines: 95% range. Data: Iowa Environmental Mesonet.</div></section>

<section class="dark"><h1>Where it fails</h1><div class="two" style="grid-template-columns:1fr 1.12fr"><ul><li><b style="color:#c8f400">Untested by people.</b> Nobody has yet counted dashes in real fog for this project.</li><li><b>Night.</b> {dark} of fog readings fall between 18:00 and 07:00, when the card is not used. Paint may be seen further than a dark truck.</li><li><b>Moving vehicle, rain, faded or unmarked rural roads, ramps, junctions.</b> The card does not apply.</li></ul>
<div style="font-size:22px"><p class="soft" style="font-size:20px;margin-bottom:6px">Unsafe share by the age of the reading, day and night</p>{stale}
<p style="font-size:21px;margin-top:14px">If daylight counts read 1.3 times too far, {mis('day', '1.3')} get an unsafe speed. Counting day and night, the card leaves {span([r['whole']['run'] for r in R])} unsafe, against {span([r['whole']['flat30'] for r in R])} for a flat 30 all winter.</p></div></div>
<div class="foot">Replay of the same airport records. Readings cluster at 0, 48 and 97 m, which hides small errors. {near50} of daylight fog readings are 48 m, two metres under the halt line.</div></section>

<section><h1>Who runs it: the crews and signs already on the road</h1><div class="two" style="grid-template-columns:1fr 1.05fr 270px;gap:34px;font-size:21.5px"><div><p><b>Patrol crew</b> of two stops at each bay every 30 minutes in the watch. One drives, one counts.</p><p><b>Control room</b> posts the card's answer on the message signs.</p><p><b>Watch:</b> from 07:00, 15 December to 15 February, until the marker is seen. {hours('watch_hours')} hours a winter in our replay.</p><p><b>Things:</b> surveyed bays with a 120 m marker, printing, flip boards, lane paint. We have no sourced rupee figure.</p></div>
<div><p><b class="red">Patrols cannot cover the whole road.</b> It is 330 km for both sides. At 40 km/h, six vehicles need about 83 minutes a pass and twelve need about 41, before any stop.</p><p><b>So start with 15 km</b> and two vehicles: about 23 minutes of driving each half hour, about 7 for stops, enough for six bays.</p><p class="soft">RoadSetu and Sadak Kavach also set fog speeds, with phones, cameras and roadside nodes. RoadSetu already takes reports in metres. Our difference is a way to get the metres without a phone.</p></div><div><img src="img/card-hindi.jpg" style="width:100%;border-radius:6px;box-shadow:0 20px 40px -24px #0a1b28aa"><p class="soft" style="font-size:16px;margin-top:8px">The Hindi card. A draft: no native reader has checked it yet.</p></div></div>
<div class="foot">Six patrol vehicles were reported in 2023, with orders to double them (IANS). Road length: about 165 km. No authority has endorsed or adopted this.</div></section>

<section><h1>The pilot answers the one question software cannot</h1><div class="two"><ul><li><b>First:</b> survey the bays on about 15 km near Mathura, put up markers and measure the dash cycle in clear weather.</li><li><b>Then:</b> compare each reading with a measured distance or a visibility meter, and log how old each reading is.</li><li><b>Night:</b> test dash counts, and reflective roadside posts as in Virginia, before any night use.</li><li><b>Stop rule:</b> if daylight counts read too far, the card stops there.</li></ul>
<div><p><b>What we expect, and do not know.</b> In Virginia, limits tied to measured fog came with a lower southbound low-visibility crash rate: 854.1 to 366.8 per 100 million vehicle miles. It used sensors, had 11 months of after data and only two fog crashes, and its authors call it preliminary.</p><p>The same report lists a California advisory system with a 242% rise in fog crashes in one study area.</p><p class="soft">We make no estimate of lives saved.</p></div></div>
<div class="foot">Virginia Transportation Research Council, report 19-R6.</div></section>

<section><h1 style="font-size:44px;margin-bottom:16px">Sources and credits</h1><ol style="font-size:14px;line-height:1.22;columns:2;column-gap:44px;padding-left:20px">{''.join(f'<li style="margin:0 0 5px;break-inside:avoid">{t}. <span class="soft" style="overflow-wrap:anywhere">{u}</span></li>' for t, u in SRC)}</ol>
<p style="font-size:16px;line-height:1.3;margin-top:12px">Repeat every measured number with one command and no network: <b>python3 build.py</b>. Python 3 standard library only. Typeface: Anek by Ek Type, SIL Open Font License. An AI assistant did most of the research, code and drafting, under the entrant's direction. The product uses no AI model.</p></section></html>'''

(HERE / 'idea.html').write_text(idea)
(HERE / 'deck.html').write_text(deck)
