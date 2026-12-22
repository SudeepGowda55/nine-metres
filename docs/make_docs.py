"""Writes docs/idea.html and docs/deck.html. Every measured number comes from results.json. Run build.py first."""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
D = json.loads((HERE.parent / 'results.json').read_text())
pc = lambda x: f'{100 * x:.0f}%'
p1 = lambda x: f'{100 * x:.1f}%'
span = lambda v: f'{100 * min(v):.0f} to {100 * max(v):.0f}%'
T1 = [r for r in D['test1'] if 'local' in r]
T2, DAY, NIGHT, T4 = D['test2'], D['test3']['day'], D['test3']['night'], {r['site']: r for r in D['test4']}
SITE2 = {r['site']: r for r in T2}
local1, feed1 = span([r['local'] for r in T1]), span([r['feed'] for r in T1])
night = {m: span([r['margin'][m][0] for r in NIGHT]) for m in ('0', '2', '6')}
day1 = span([r['k']['1'][0] for r in DAY])
dark = span([r['dark'] for r in T2])
slow = f"{100 * min(r['local_needless'] for r in T2):.1f} to {100 * max(r['local_needless'] for r in T2):.1f}%"
core = D['core_window']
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
 ('Yamuna Expressway authority: message signs, patrols and control centre', 'yamunaexpresswayauthority.com/About-Us/Infrastructure/yamuna-expressway/provisions'),
 ('IANS in ProKerala, 10 Dec 2023: six patrol vehicles, to be doubled', 'prokerala.com/news/articles/a1486550.html'),
 ('The Federal, 16 Dec 2025: Mathura pile-up', 'thefederal.com/category/news/severe-fog-sparks-deadly-chain-collision-on-yamuna-expressway-several-feared-dead-220906'),
 ('Virginia Transportation Research Council, report 19-R6, Interstate 77', 'vtrc.virginia.gov/media/vtrc/vtrc-pdf/vtrc-pdf/19-R6.pdf'),
 ('Drive With Care: a US guide that counts lane dashes in fog. Read as a search extract only', 'drivewithcare.org/driving-in-fog-low-visibility'),
 ('wetter.com: German marker posts, 50 m apart, used to judge fog', 'wetter.com/magazin/nebelschlussleuchte-wann-sie-erlaubt-ist-tempo-50-bussgeld-alle-infos-stvzo-auto-wichtig-achtung_aid_6ad080b1211077aa8601b819.html'),
 ('RoadSetu and Sadak Kavach, public entries on fog speed', 'github.com/meenakshisatpathy20-del/ROADSETU and github.com/ashfaque-rifaye/sadak-kavach'),
]
c = lambda *n: '<sup>' + ', '.join(map(str, n)) + '</sup>'
FACE = '''@font-face{font-family:Anek;src:url(../assets/anek.woff2);font-weight:100 800;font-stretch:75% 125%}
*{box-sizing:border-box;margin:0}body{font-family:Anek;color:#0a1b28;-webkit-print-color-adjust:exact;font-variant-numeric:tabular-nums}
h1,h2,h3{font-stretch:82%;font-weight:750;line-height:1.04;letter-spacing:-.01em;text-wrap:balance}p,li{text-wrap:pretty}
table{border-collapse:collapse;width:100%}th{text-align:left;font-weight:600;color:#44596a;vertical-align:bottom;line-height:1.15}
.hl{background:linear-gradient(transparent 55%,#c8f400 55% 92%,transparent 92%)}.red{color:#d90416;font-weight:700}'''

cards = ''.join(f"<tr><td><b>{a}</b></td><td>{m} m</td><td><b>{s}</b></td></tr>" for a, m, s in (
    ('14 or more', 126, '75, keep the order'), ('10 to 13', 90, '60'), ('8 to 9', 72, '50'), ('5 to 7', 45, '40'), ('4', 36, '30')))
cards += '<tr><td><b>3 or fewer</b></td><td>under 36 m</td><td class="red">Hold traffic</td></tr>'
assert [(r['dashes'], r['metres'], r['speed']) for r in D['card']] == [(14, 126, 75), (10, 90, 60), (8, 72, 50), (5, 45, 40), (4, 36, 30)]

evid = ''.join(f"<tr><td>{r['site']}</td><td>{r['feed_from']}, {r['km']} km</td><td>{pc(r['feed'])}</td><td><b>{pc(r['local'])}</b></td><td>{r['fog']}</td></tr>" for r in T1)
flat = ''.join(f"<tr><td>{r['site']}</td><td>{pc(r['flat60'])}</td><td>{pc(r['flat30'])}</td><td><b>{pc(r['local'])}</b></td><td>{p1(r['local_needless'])}</td><td>{r['fog']:,}</td></tr>" for r in T2)
nights = ''.join(f"<tr><td>{r['site']}</td>" + ''.join(f"<td>{pc(r['margin'][m][0])}</td>" for m in ('0', '2', '4', '6')) + f"<td>{pc(d['k']['1'][0])}</td></tr>" for r, d in zip(NIGHT, DAY))

idea = f'''<!doctype html><html lang="en"><meta charset="utf-8"><title>Nine Metres: idea document</title><style>{FACE}
@page{{size:A4;margin:15mm 17mm 14mm}}body{{font-size:10.4pt;line-height:1.34}}h1{{font-size:31pt}}h2{{font-size:15.5pt;margin:7pt 0 3pt;padding-top:4pt;break-after:avoid}}
p+p,ul,ul+p{{margin-top:5pt}}td,.nw{{white-space:nowrap}}ul{{padding-left:14pt}}li+li{{margin-top:2pt}}sup{{font-size:7pt;color:#44596a;line-height:0}}
table{{font-size:9.7pt;margin:7pt 0;break-inside:avoid}}th,td{{padding:2.6pt 8pt 1.8pt 0;border-bottom:.6pt solid #c9d7e0}}
.top{{font-size:12.5pt;margin:5pt 0 9pt;max-width:150mm}}.meta{{color:#44596a}}img{{width:100%;display:block;margin:8pt 0 3pt}}.cap{{font-size:8.8pt;color:#44596a}}
.src{{font-size:8.3pt;line-height:1.27;padding-left:15pt}}.src li+li{{margin-top:1pt}}.src span{{color:#44596a;overflow-wrap:anywhere}}.box{{background:#0a1b28;color:#fff;padding:8pt 11pt 6pt;margin:8pt 0;break-inside:avoid}}</style>
<h1>Nine Metres</h1><p class="top">A fog speed limit that a patrol crew can measure on the spot, by counting lane dashes. No sensor and no phone app.</p>
<p class="meta">Road Safety Innovation Challenge and Hackathon 2027, IIT Madras. Entrant: Sudeep, solo.</p>

<h2>Theme</h2><p>Safer Speeds on Rural Roads and Highways: speed management, low-cost enforcement and night visibility.</p>

<h2>Problem definition</h2>
<p>Fog and mist crashes killed 17,015 people in India in 2025, up 12.6% from 15,115 in 2024. There were 37,513 such crashes. Uttar Pradesh alone had 9,184 crashes and 5,066 deaths.{c(1)}</p>
<p>Fog changes by the hour. The limit does not. The Yamuna Expressway limit falls from 100 to 75 km/h on 25 November 2026 and stays there until 15 February 2027.{c(6)} At 75 km/h a vehicle needs about 120 metres to stop, interpolated from the Indian Roads Congress (IRC) table.{c(2)} If the driver can see 45 metres, 75 is far too fast. On a clear afternoon it may be slower than it needs to be.</p>
<p>Authorities already have a rule for the worst fog. The Yamuna authority was reported in December 2025 as stopping vehicles when visibility falls below 50 metres. UPEIDA announced the same in November 2026, with police convoys as the other option.{c(7, 8)} NHAI now advises 30 km/h in low visibility.{c(9)} <b>None of the reports we read describes how anyone on the road is meant to measure 50 metres.</b> We did not find the official order texts, and we do not know if the Yamuna rule applies again this winter.</p>

<h2>Road users and place</h2>
<p>Bus passengers, truck crews and car occupants on the Yamuna Expressway, Greater Noida to Agra, in December and January fog. The first users are the patrol crews and control room of the operator, Jaypee Infratech, and the authority, YEIDA. UPEIDA expressways, NHAI project directors and district road safety committees come next.</p>
<p>The expressway already has message signs that show weather and speed warnings, 24-hour patrol vehicles with mobile radio, and a central control centre.{c(10)} The missing piece is a number for them to pass along.</p>

<h2>Proposed solution</h2>
<img src="img/road-crop.jpg" style="width:92mm"><p class="cap">The working page. A drawn road, for illustration: five dashes counted past the nearest, so at least 45 metres seen, and the card says 40.</p>
<p>IRC standard lane lines are a 3 metre mark and a 6 metre gap, so dashes repeat every nine metres.{c(4)} The road is its own ruler. The crew counts, looks at a printed card and calls the control room, which changes the sign.</p>
<table><thead><tr><th>Whole dashes seen, not counting the nearest</th><th>Seen, at least</th><th>Highest speed to post, km/h</th></tr></thead><tbody>{cards}</tbody></table>
<ul><li><b>Skip the nearest dash.</b> If you count it, five dashes can mean only 39 metres. If you skip it, five whole dashes always mean at least 45.</li>
<li><b>Five or fewer: the crew cannot confirm 50 metres.</b> The operator's own halt or convoy rule then applies, whatever the card shows.</li>
<li><b>Measure first.</b> Nine metres is a standard, not a survey of this road. In clear weather, crews count dashes between two distance stones and correct the card.</li>
<li><b>Do not count past 13.</b> At 117 metres a dash is about one arcminute tall from a car, near the limit of eyesight. For higher rows, crews use a roadside marker at a known distance.</li></ul>
<p>The proof of concept is one web page that works offline. It draws the road, produces a draft amended order, the card in English and Hindi and a watch roster for any road, and shows every test below, failures included.</p>

<h2>Novelty</h2>
<p>Judging fog by road markings is not new. A US driving guide counts lane dashes, and Germans use marker posts 50 metres apart.{c(14, 15)} We found no Indian version tied to IRC markings and stopping distances, and no test of local against remote readings for setting a fog limit. This rests on web searches, not a systematic review.</p>
<p>At least two other public entries cover fog speed. RoadSetu speaks warnings through a phone and also takes reports by text message. Sadak Kavach combines cameras, roadside nodes and forecasts.{c(16)} Nine Metres is narrower: a way for a person to get the distance in metres with nothing but the road, inside an order the authority already issues.</p>

<h2>Road safety impact</h2>
<p>If a driver cannot stop within the distance they can see, they hit what is ahead. The card links the posted speed to that distance. We make no estimate of lives saved, because nothing here measures it.</p>
<p>The closest published evidence is mixed. On Interstate 77 in Virginia, limits tied to measured fog came with a fall in the southbound low-visibility crash rate from 854.1 to 366.8 per 100 million vehicle miles. That system used sensors and electronic signs, had 11 months of after data and two fog crashes, and its authors call the result preliminary. They also saw little response from drivers in very dense fog. The same report lists a California advisory system with a 242% rise in fog crashes in one study area.{c(13)}</p>

<h2>Evidence and feasibility</h2>
<p>We replayed four winters of airport visibility records, November to February, 2022-23 to 2025-26.{c(5)} An airport stands in for the road. A fog reading is one below 120 metres. Unsafe means the posted speed needs more road than there was.</p>
<table><thead><tr><th>Site</th><th>Next airport</th><th>Live feed from next airport: unsafe</th><th>Local reading, 30 min old: unsafe</th><th>Fog readings</th></tr></thead><tbody>{evid}</tbody></table>
<p>So a limit set from a distant feed misses most fog, and a reading taken on the spot mostly does not. <b>The local column is a best case.</b> It is the same airport sensor half an hour earlier, not a dash count. The feeds are 90 to 285 km away, and a closer one could do better.</p>
<p><b>The harder baseline is a plain lower limit.</b> We added this after seeing the first test.</p>
<table><thead><tr><th>Site</th><th>Flat 60: unsafe</th><th>Flat 30: unsafe</th><th>Local: unsafe</th><th>Clear readings slowed by local</th><th>Fog readings</th></tr></thead><tbody>{flat}</tbody></table>
<p>A flat 60 or 30 slows every clear hour of the winter. The local reading slows {slow} of them. A flat 30 comes close on safety at Delhi and Lucknow and <b>wins at Patna</b>.</p>
<p><b>The Mathura night.</b> At least 13 people died in a pile-up near milestone 127 at about 4:30 am on 16 December 2025, in dense fog.{c(12)} Delhi airport recorded {at430:,} metres at that time. The airport did not show the fog on the road. This does not show that a card would have prevented the crash.</p>
<p><b>Feasible now:</b> printed cards, existing patrols, existing signs. The code needs only Python 3, and one command repeats every number: <b>python3 build.py</b>.</p>

<h2>Where it fails</h2>
<div class="box"><b>Nobody has yet tested a person counting dashes in real fog for this project.</b> Software cannot settle it. It is the first job of the pilot.</div>
<ul><li><b>Night.</b> {dark} of fog readings fall between 18:00 and 07:00. Bright reflective paint may be visible further than a dark vehicle. If night counts read 1.6 times too far, {night['0']} of fog readings get an unsafe speed. Taking two dashes off still leaves {night['2']}. Taking six off leaves {night['6']}, against {day1} for a true count. We chose six as a provisional default after seeing this, and the 1.6 is an assumption. This does not show that the card works at night.</li>
<li><b>Rain, faded or unmarked rural roads, ramps and junctions.</b> The card does not apply. It is for fog on marked, divided highways.</li>
<li><b>Fast changes.</b> Even a perfect local reading leaves {local1} unsafe, because fog thickens between readings. Fog between two patrol readings is also missed.</li>
<li><b>Coarse data.</b> Airport readings cluster at 0, 48 and 97 metres, which hides small miscounts. This is not proof that miscounts are harmless.</li>
<li><b>Watch hours.</b> Our hour-by-hour table beat a plain 22:00 to 10:00 rule clearly only at Amritsar ({pc(T4['Amritsar']['table']['0.05']['caught'])} of fog readings against {pc(T4['Amritsar']['simple']['caught'])}, but by watching {pc(T4['Amritsar']['table']['0.05']['hours'])} of winter hours against {pc(T4['Amritsar']['simple']['hours'])}), and it failed at Jaipur ({pc(T4['Jaipur']['table']['0.05']['caught'])} against {pc(T4['Jaipur']['simple']['caught'])}). The plain rule is the default.</li>
<li><b>Drivers may ignore the sign.</b> The card sets a better number. It does not enforce it.</li></ul>

<h2>Who runs it after the pilot, and what it takes</h2>
<p>Each October one person regenerates the order, card and roster. In watch hours, crews count every 30 minutes from a moving or protected vehicle, never on foot in the lane. The control room changes the sign. In 2023 the expressway was reported to have six patrol vehicles, with orders to double them.{c(11)} The running needs are printing, flip boards where there is no electronic sign, lane paint upkeep and patrol time. We quote no rupee figure, because we have no sourced one.</p>
<p><b>Pilot.</b> On one marked section, crews compare each count with a measured distance or a visibility meter, by day and at night. That sets the night margin. If night counts cannot be made reliable, the card is limited to daylight fog.</p>

<h2>Sources, data and tools</h2>
<ol class="src">{''.join(f'<li>{t}. <span>{u}</span></li>' for t, u in SRC)}</ol>
<p class="cap" style="margin-top:5pt">Code: Python 3 standard library and plain web code, with no other libraries. Typeface: Anek by Ek Type, SIL Open Font License. An AI assistant helped with research, code and drafting. The product itself uses no AI model. No road authority, standards body or institute has endorsed this work. No native reader has yet checked the Hindi card.</p></html>'''

W, L = 1120, 150
X = lambda v: L + v * (W - L - 30)
plot = ''.join(f'<line x1="{X(v)}" x2="{X(v)}" y1="0" y2="322" stroke="#d3dfe7"/><text x="{X(v)}" y="346" text-anchor="middle" font-size="18">{pc(v)}</text>' for v in (0, .25, .5, .75, 1))
for i, r in enumerate(T1):
    y = 24 + i * 46
    plot += f'<text x="0" y="{y + 7}" font-size="22" font-weight="600">{r["site"]}</text>'
    for k, dy, col in (('local', -7, '#1257d6'), ('feed', 7, '#d9480f')):
        a, b = r[k + '_ci']
        plot += f'<line x1="{X(a)}" x2="{X(b)}" y1="{y + dy}" y2="{y + dy}" stroke="{col}" stroke-width="3" opacity=".45"/><circle cx="{X(r[k])}" cy="{y + dy}" r="8" fill="{col}" stroke="#fff" stroke-width="2"/>'

m = lambda v: 10 + v * 8.2
strip = '<svg viewBox="0 0 1136 214" width="1136" style="margin-top:auto;margin-bottom:34px"><rect width="1136" height="70" rx="8" fill="#22394a"/>'
strip += ''.join(f'<rect x="{m(4.5 + 9 * i)}" y="30" width="{3 * 8.2}" height="10" fill="{"#fff" if i == 0 else "#c8f400" if i < 6 else "#7d93a3"}"/>' for i in range(0, 14))
strip += f'<rect x="{m(54)}" width="{1136 - m(54)}" height="70" rx="8" fill="#dbe8f0" opacity=".93"/><text x="{m(54) + 22}" y="44" font-size="24" fill="#0a1b28">fog: five whole dashes past the nearest, so at least 45 m</text>'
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
<section><h1>What is new: a fog limit that a patrol can measure with the road itself</h1><div class="two" style="grid-template-columns:1.02fr 1fr"><img src="img/road-fog.jpg" style="width:100%;border-radius:10px"><div>
<p><b class="hl">New, as far as we found:</b> a dash count tied to IRC markings and IRC stopping distances, a counting rule that does not overstate the distance on a road whose dash cycle was measured, and a test of local against remote readings for setting a fog limit.</p>
<p><b>Not new:</b> judging fog by road markings. A US guide counts dashes and Germans use marker posts.</p>
<p class="soft">This rests on web searches, not a systematic review.</p></div></div>
<div class="foot">Nine Metres. Theme: Safer Speeds on Rural Roads and Highways. Entrant: Sudeep, solo. No sensor and no phone app.</div></section>

<section class="dark"><h1>The rule says stop below 50 metres. We found no published way to measure it on the road.</h1><div class="two"><div><p>The Yamuna Expressway authority was reported in December 2025 as stopping vehicles when fog cuts visibility below 50 metres. UPEIDA announced the same in November 2026.</p><p>None of the reports we read says how a crew should measure 50 metres.</p></div>
<div><p>Meanwhile the posted limit is one number for the season: 75 km/h from 25 November 2026 to 15 February 2027.</p><p>At 75 km/h a vehicle needs about <b style="color:#c8f400">120 metres</b> to stop.</p></div></div>{strip}
<div class="foot">Indian Masterminds, 18 Dec 2025. PTI in ThePrint, 18 Nov 2026. UNI, 24 Nov 2026. IRC:SP:84 Table 2.7, interpolated. We have press reports, not the order texts.</div></section>

<section class="dark"><h1>Fog and mist killed 17,015 people in India in 2025</h1><div class="two" style="align-items:center;margin-top:70px"><div class="huge">17,015</div><div><p>Up 12.6% from 15,115 in 2024, in 37,513 crashes.</p><p>Uttar Pradesh alone: 5,066 deaths in 9,184 crashes.</p><p>First place to use it: the Yamuna Expressway, for bus passengers, truck crews and car occupants in winter fog.</p></div></div>
<div class="foot">Ministry of Road Transport and Highways, Road Accidents in India 2025, Table 3.8 and Annexure 25.</div></section>

<section><h1>The card: count dashes, read the speed</h1><div class="two" style="grid-template-columns:1.15fr 1fr"><table><thead><tr><th>Whole dashes seen,<br>not counting the nearest</th><th>Seen, at least</th><th>Highest speed, km/h</th></tr></thead><tbody>{cards}</tbody></table>
<ul><li><b>Skip the nearest dash.</b> Counting it can overstate the distance by up to 6 metres.</li><li><b class="red">Five or fewer: cannot confirm 50 m.</b> The operator's own halt or convoy rule applies first.</li><li><b>Measure the cycle first.</b> Nine metres is the IRC standard, not a survey of this road.</li><li>Past 13, use a roadside marker at a known distance.</li></ul></div>
<div class="foot">IRC:35-2015 clause 4.7.1: 3 m mark, 6 m gap. IRC:SP:84 Table 2.7 and IRC:66-1976 Table 1: stopping distances. The web page prints the card in English and Hindi.</div></section>

<section><h1 style="font-size:54px">A distant feed misses the fog, so measure on the spot</h1><div class="key"><span><i style="background:#1257d6"></i>Perfect local reading, 30 minutes old: the best case for a patrol</span><span><i style="background:#d9480f"></i>Live feed from the next airport</span></div>
<svg viewBox="0 0 {W} 356" width="1090">{plot}</svg><p style="font-size:22px;margin-top:6px">Share of fog readings given an unsafe speed: {local1} for the local reading, {feed1} for the feed. <b>An airport stands in for the road. This is not a test of dash counting.</b></p>
<div class="foot">Our replay of airport records, November to February, 2022-23 to 2025-26. Lines: 95% range. Feeds: 90 to 285 km away. Data: Iowa Environmental Mesonet.</div></section>

<section><h1>Against a plain lower limit: far less needless slowing, mixed safety</h1><table><thead><tr><th>Site</th><th>Flat 60: unsafe</th><th>Flat 30: unsafe</th><th>Local reading: unsafe</th><th>Clear readings slowed by local</th><th>Fog readings</th></tr></thead><tbody>{flat}</tbody></table>
<p style="margin-top:22px">A flat limit slows every clear hour of the winter. <b class="red">At Patna, flat 30 is safer than the local reading.</b> Flat 30 fails only below 30 metres, because a limit cannot hold traffic.</p>
<div class="foot">Added after we saw the first test. Unsafe: the posted speed needs more road than the reading showed. Local: same airport sensor 30 minutes earlier.</div></section>

<section class="dark"><h1>Where it fails</h1><div class="two" style="grid-template-columns:1fr 1.12fr"><ul><li><b style="color:#c8f400">Untested by people.</b> Nobody has yet counted dashes in real fog for this project.</li><li><b>Night.</b> {dark} of fog readings fall between 18:00 and 07:00. Reflective paint may be seen further than a dark truck.</li><li><b>Rain, faded or unmarked rural roads, ramps, junctions.</b> The card does not apply.</li><li><b>Between readings.</b> Fog can thicken within 30 minutes.</li></ul>
<div><p class="soft" style="font-size:20px;margin-bottom:6px">Unsafe share if night counts read 1.6 times too far, by dashes taken off</p><table><thead><tr><th>Site</th><th>None</th><th>2 off</th><th>4 off</th><th>6 off</th><th>True count</th></tr></thead><tbody>{nights}</tbody></table><p style="font-size:21px;margin-top:14px">Six off is a provisional default, chosen after seeing this. The 1.6 is an assumption. This does not show that the card works at night.</p></div></div>
<div class="foot">Simulation on the same airport records, with counts off by up to two dashes. Readings cluster at 0, 48 and 97 m, which hides small errors.</div></section>

<section><h1>Who runs it: the people and signs already on the road</h1><div class="two" style="grid-template-columns:1fr 1fr 292px;gap:38px;font-size:23px"><div><p><b>Patrol crew</b> counts every 30 minutes in watch hours, from a moving or protected vehicle, and calls it in.</p><p><b>Control room</b> posts the card's speed on the message signs.</p><p><b>One person</b> regenerates the order, card and roster each October.</p></div>
<div><p><b>What it takes to keep running:</b> printing, flip boards where there is no electronic sign, lane paint upkeep and patrol time.</p><p class="soft">We give no rupee figure, because we have no sourced one.</p><p>The Yamuna authority already lists message signs, 24-hour patrol vehicles with mobile radio, and a control centre.</p></div><div><img src="img/card-hindi.jpg" style="width:100%;border-radius:6px;box-shadow:0 20px 40px -24px #0a1b28aa"><p class="soft" style="font-size:16px;margin-top:8px">The Hindi card, from the web page. A draft: no native reader has checked it yet.</p></div></div>
<div class="foot">Yamuna Expressway authority, provisions page. No authority has endorsed or adopted this. RoadSetu and Sadak Kavach, two other public entries, also cover fog speed, using phones, cameras and roadside nodes.</div></section>

<section><h1>The pilot answers the one question software cannot</h1><div class="two"><ul><li><b>First:</b> measure the dash cycle on one marked section, in clear weather.</li><li><b>Then:</b> compare each count with a measured distance or a visibility meter, by day and at night.</li><li><b>Set the night margin</b> from that record.</li><li><b>Stop rule:</b> if night counts cannot be made reliable, the card is for daylight fog only.</li></ul>
<div><p><b>What we expect, and do not know.</b> In Virginia, limits tied to measured fog came with a lower southbound low-visibility crash rate: 854.1 to 366.8 per 100 million vehicle miles. It used sensors, had 11 months of after data, and its authors call it preliminary.</p><p>The same report lists a California advisory system with a 242% rise in fog crashes in one study area.</p><p class="soft">We make no estimate of lives saved.</p></div></div>
<div class="foot">Virginia Transportation Research Council, report 19-R6.</div></section>

<section><h1 style="font-size:44px;margin-bottom:16px">Sources and credits</h1><ol style="font-size:15.6px;line-height:1.26;columns:2;column-gap:44px;padding-left:20px">{''.join(f'<li style="margin:0 0 7px;break-inside:avoid">{t}. <span class="soft" style="overflow-wrap:anywhere">{u}</span></li>' for t, u in SRC)}</ol>
<p style="font-size:18px;margin-top:16px">Repeat every number with one command and no network: <b>python3 build.py</b>. Python 3 standard library only. Typeface: Anek by Ek Type, SIL Open Font License. An AI assistant helped with research, code and drafting. The product uses no AI model.</p></section></html>'''

(HERE / 'idea.html').write_text(idea)
(HERE / 'deck.html').write_text(deck)
