# Nine Metres

The Yamuna Expressway fog limit is one number for the season. Nine Metres is a printed card that lets a patrol crew stop, look and count lane dashes to six, then tell the control room one of three things: keep the limit, post 40, or stop traffic. It needs no sensor and no phone app.

Fog and mist crashes killed 17,015 people in India in 2025, says the road ministry ([Road Accidents in India 2025](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%202025.pdf), Table 3.8). The Yamuna Expressway authority was [reported in December 2025](https://indianmasterminds.com/news/yamuna-expressway-fog-safety-vehicle-halt-supreme-court-169113) as stopping vehicles when visibility falls below 50 metres. None of the reports we read says how a crew should check that. We have press reports, not the order texts, and we do not know if the rule applies again this winter.

- Live page: https://nine-metres.vercel.app
- Demo video, under two minutes: https://github.com/SudeepGowda55/nine-metres/blob/main/docs/nine-metres-demo.mp4
- Code: https://github.com/SudeepGowda55/nine-metres

Entry for the Road Safety Innovation Challenge and Hackathon 2027 (IIT Madras). Theme: Safer Speeds on Rural Roads and Highways. First place to use it: the Yamuna Expressway, Greater Noida to Agra.

**Read every 30 minutes in daylight, the card is safer than the 50 m halt rule alone at all five airports we replayed, and it slows 0.3 to 1.4% of clear readings, against 100% for a flat 30 all winter.** That is a replay of four winters of airport records. In its shorter watch hours it is less safe by day than a flat 30 at three of the five, and than the halt rule read all day at Amritsar.

**Nobody has yet tested a person counting dashes in real fog for this project.** Software cannot prove that step. It is the first job of a pilot. **Version one is for daylight only**, and 47 to 65% of the fog readings we tested came at night.

## Run it

You need Python 3 (run on 3.9 and 3.12). There is nothing to install, no key and no network.

```
python3 build.py       # runs every backtest, writes results.json and index.html (about 10 seconds)
python3 selfcheck.py   # checks the card and two readings worked by hand
```

Then open `index.html` in a browser. It is already built, so you can also open it straight away. It has three screens:

- **The road.** Drag the fog and see the dashes, the card's answer and the posted 75. The road is a drawing, not footage.
- **Make the order.** Fill in a road and print a draft order, the card in English and Hindi, and a watch roster with a log. Every sheet is marked as a draft for the authority to review.
- **Does it hold up?** Every test below, failures beside successes.

## The card

| What the stopped crew can see | Seen, at least | What to post |
|---|---|---|
| The marker standing 120 m from the bay | 120 m | 75 km/h, keep the order |
| No marker, but six dashes or more | 54 m | 40 |
| Five dashes or fewer | 50 m not confirmed | Halt: the operator's own below-50 m rule |

- **Skip the nearest dash.** If you count it, six dashes can mean only 48 m. If you skip it, six whole dashes always mean at least 54 m.
- **Count only when stopped**, at a surveyed counting bay behind protection. At 40 km/h a vehicle passes more than one dash a second, so a moving crew can count too many. The rule above does not hold for a moving vehicle.
- **Each bay needs a marker 120 m ahead.** Without one the card can still call 40 or a halt, but it never keeps the full limit, so every clear reading taken there is slowed to 40.
- **Why count at all, if there is a marker?** Two posts, at 50 and 120 m, would do the same job at a surveyed bay. The dashes are the half that is already on the road.
- **Nine metres is a default.** It is the IRC:35-2015 standard (3 m mark, 6 m gap), not a survey of any road. Count dashes between two distance stones in clear weather and enter the result.
- **No halt rule on your road?** Untick the box in the order form. The card then posts 40 at five dashes or more, 30 at four, and stops traffic only at three or fewer.

## What we measured

We replayed airport visibility records from November to February, winters 2022-23 to 2025-26. An airport stands in for the road. A fog reading is one below 120 m, the distance 75 km/h needs, so by definition today's 75 is unsafe in every one. "Unsafe" means the posted speed needs more road than the reading showed. The local reading is the same airport sensor 30 minutes earlier, which is the best case for a crew, and it gets the highest count the distance allows. None of this tests dash counting. We chose the three answers and the watch hours after seeing these same winters, so none of this is a fresh test.

**Against simpler rules.** Daylight fog readings, 07:00 to 18:00. First figure: share given an unsafe speed. In brackets: share where the rule stops traffic. Stopping always scores as safe, so read the two together. No reading comes before 07:00, so 75 stays up for the first half hour of a foggy morning. From 07:30, with a reading every 30 minutes, the unsafe share is 1 to 18%.

| Rule | Delhi (285) | Lucknow (278) | Amritsar (845) | Varanasi (269) | Patna (105) | Clear readings slowed |
|---|---|---|---|---|---|---|
| Flat 60 all winter | 64% (0%) | 76% (0%) | 82% (0%) | 82% (0%) | 42% (0%) | 100% |
| Flat 30 all winter | 21% (0%) | 14% (0%) | 52% (0%) | 26% (0%) | 0% (0%) | 100% |
| 75, and stop traffic below 50 m | 39% (61%) | 30% (70%) | 23% (77%) | 25% (75%) | 61% (39%) | 0.0 to 0.5% |
| Our first card: five speeds, no halt rule | 24% (21%) | 24% (14%) | 18% (52%) | 21% (28%) | 38% (0%) | 0.3 to 1.4% |
| Our first card with the halt rule | 23% (61%) | 23% (70%) | 16% (77%) | 20% (75%) | 38% (39%) | 0.3 to 1.4% |
| **The card, every 30 minutes, all daylight** | 21% (61%) | 21% (70%) | 15% (77%) | 19% (75%) | 30% (39%) | 0.3 to 1.4% |
| The card on a road with no halt rule | 22% (21%) | 22% (14%) | 16% (52%) | 20% (28%) | 30% (0%) | 0.3 to 1.4% |
| The card with no 120 m marker | 19% (61%) | 20% (70%) | 12% (77%) | 17% (75%) | 15% (39%) | 95.6 to 96.3% |
| **The card in its watch hours, 75 otherwise** | 28% (58%) | 26% (65%) | 29% (65%) | 23% (71%) | 34% (35%) | 0.3 to 1.1% |

- **Read every 30 minutes, the card is safer than the reported halt rule alone at every site.** With 75 above 50 m, that rule leaves 23 to 61% unsafe. The card leaves 15 to 30%. In its watch hours only, it falls behind at Amritsar: 29% against 23%.
- **Three answers were slightly safer than our first card's five speeds at every site,** so we dropped the first card. The price is speed: lighter fog gets 40 where the old card allowed 50 or 60.
- **In its watch hours only, the card is less safe by day than a flat 30 at Delhi, Lucknow and Patna.** What it wins is not slowing the whole winter.
- **It stops a lot of traffic.** 30 to 62% of these fog readings are 48 m, two metres under the halt line, so that share depends heavily on the line.
- **The 40 rests on the IRC distance, not on this test.** Posting 30 in the middle row scores the same.

**What the watch covers.** The fixed watch is 07:00 to 10:00, 15 December to 15 February. It runs on through daylight until the marker is seen. Each reading counts as half an hour, and gaps in the records are not filled.

| Site | Daylight fog readings watched | Watch hours a winter | Halt hours in the watch, a winter | Fog readings at night | Day and night, card: unsafe | Day and night, flat 30: unsafe |
|---|---|---|---|---|---|---|
| Delhi | 91% | 194 | 22 | 60% | 71% | 21% |
| Lucknow | 93% | 161 | 25 | 65% | 74% | 18% |
| Amritsar | 82% | 217 | 73 | 64% | 74% | 60% |
| Varanasi | 94% | 167 | 27 | 48% | 60% | 22% |
| Patna | 95% | 190 | 5 | 47% | 65% | 0% |

Day and night together, a flat 30 all winter is far safer than this card, because the card does nothing after dark. A lower limit at night is the obvious partner, and that is the authority's choice.

**How old can a reading be?** Unsafe share by the age of the reading, day and night, because this tests the reading and not the card's hours.

| Site | 30 min | 60 min | 90 min | 120 min | Fog readings |
|---|---|---|---|---|---|
| Delhi | 12% | 24% | 34% | 44% | 702 |
| Lucknow | 9% | 17% | 26% | 33% | 716 |
| Amritsar | 8% | 15% | 21% | 26% | 2194 |
| Varanasi | 10% | 17% | 24% | 31% | 354 |
| Patna | 21% | 41% | 56% | 67% | 198 |

**A local reading was safer than every distant airport feed we tried.** The same card fed by another airport, day and night. We tried every bundled airport as the feed for every other. Each feed is scored on the readings it shares with the site.

| Site | Nearest feed that could be scored | Nearest: unsafe | Best | Median | Worst | Local reading | Fog readings (nearest feed) |
|---|---|---|---|---|---|---|---|
| Delhi | Agra, 177 km | 49% | 40% | 69% | 98% | 12% | 711 (68) |
| Lucknow | Varanasi, 245 km | 47% | 36% | 74% | 94% | 9% | 796 (551) |
| Amritsar | Chandigarh, 212 km | 81% | 76% | 86% | 98% | 8% | 2347 (213) |
| Varanasi | Patna, 224 km | 91% | 36% | 73% | 93% | 8% | 514 (510) |
| Patna | Gaya, 95 km | 72% | 52% | 71% | 92% | 22% | 199 (92) |
| Agra | Delhi, 177 km | 79% | 40% | 79% | 95% | 10% | 42 (42) |
| Chandigarh | Amritsar, 212 km | 34% | 34% | 83% | 97% | 14% | 36 (35) |

Delhi's second airport, 9 km away, had too few fog readings to score. This shows only that the reading must be local. A visibility sensor beside the road would pass the same test, and would also work at night and between patrols. Where an authority can buy and maintain one, it is the better choice.

## Where it fails

- **At night.** Bright paint can be seen past a dark vehicle, so a count could read too far. If night readings ran 1.6 times too far, 25 to 87% of night fog readings would get an unsafe speed. The 1.6 is an assumption. The card is not used from 18:00 to 07:00.
- **If daylight counts read too far.** At 1.3 times the true distance, 11 to 54% of daylight fog readings get an unsafe speed.
- **From a moving vehicle.** The count can read high. It must be made when stopped.
- **In rain.** The card does not apply. It was not designed or tested for rain or spray.
- **On rural roads with faded or missing lines, and on ramps and junctions.** There is nothing reliable to count. The card is for marked, divided highways.
- **Between readings.** Fog thickens within 30 minutes, and patrols cannot cover a whole expressway that often.
- **Small miscounts are hidden, not harmless.** Airport readings cluster at 0, 48 and 97 m, so the tests cannot show the effect of a one-dash error.
- **The Hindi card** has not been checked by a native reader.

We make no estimate of lives saved.

## Who runs it, and what it takes to keep running

The patrol crews and control room of the road operator run it, under an order from the road authority. For the Yamuna Expressway those are Jaypee Infratech and YEIDA. Neither has seen or approved this.

- **Coverage.** The expressway is about 165 km, or 330 km for both sides. At 40 km/h, six vehicles need about 83 minutes for one pass and twelve need about 41, before any stop or crash duty. Six is the number reported in 2023, with orders to double it. Patrols cannot give the whole road a reading every 30 minutes.
- **So the pilot is about 15 km**, both sides. Two vehicles share the 30 km loop. That is about 23 minutes of driving at 40 km/h in each half hour, which leaves about 7 for stops, or three two-minute stops a vehicle. That is six bays. In thick fog they will be slower, so the pilot logs the real interval.
- **Crew.** Two people a vehicle: one drives, one counts. The watch ran 161 to 217 hours a winter in our replay, so about 640 to 870 person-hours.
- **Things.** A surveyed safe stopping place and a 120 m marker for each bay, printing, flip boards where there is no electronic sign, and lane paint upkeep. We quote no rupee figure because we have no sourced one.
- **The pilot** compares readings with a measured distance or a visibility meter, by day and at night. For night it also tries counting reflective roadside posts, as Virginia researchers did in the 1970s.

The expressway authority lists a meteorological system, and the firm behind the traffic system says "MET provides environmental data to the control centre". We do not know if it reports visibility in metres, how many points it covers or if it still works. The card is for the road between such stations, for checking them, and for highways that have none.

## Data, sources and credits

| What | Source | Terms |
|---|---|---|
| Airport visibility, bundled in `data/` | [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/request/download.phtml), Iowa State University | Public domain, credited. Trimmed to November to February, 2022-23 to 2025-26, time in IST, visibility in statute miles |
| Stopping distances at 40, 60, 80 and 100 km/h | [IRC:SP:84-2014](https://law.resource.org/pub/in/bis/irc/irc.gov.in.sp.084.2014.pdf), Table 2.7. The [2019 edition](https://law.resource.org/pub/in/bis/irc/irc.gov.in.sp.084.2019.pdf) has the same values | Quoted |
| Stopping distance at 30 km/h | [IRC:66-1976](https://law.resource.org/pub/in/bis/irc/irc.gov.in.066.1976.pdf), Table 1 | Quoted |
| Lane dash cycle | [IRC:35-2015](https://law.resource.org/pub/in/bis/irc/irc.gov.in.035.2015.pdf), clause 4.7.1 and Table 4.4 | Quoted |
| Counting stripes to judge fog, the main precedent | [Virginia report 76-R6](https://vtrc.virginia.gov/media/vtrc/vtrc-pdf/vtrc-pdf/76-r6.pdf), 1975, page 4 | Cited |
| Weather system on the expressway | [Authority's provisions page](https://www.yamunaexpresswayauthority.com/About-Us/Infrastructure/yamuna-expressway/provisions) and [Efkon interview, TrafficInfraTech](https://trafficinfratech.com/article/the-challenges-were-the-ambitious-timelines-reshma-desai) | Cited |
| Fog deaths | [Road Accidents in India 2025](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%202025.pdf), Table 3.8 and Annexure 25 | Cited |
| Typeface | [Anek](https://github.com/EkType/Anek) by Ek Type | SIL Open Font License, in `assets/OFL.txt` |

Speeds between the IRC rows are linear, and distances are rounded up to whole dashes. The other sources, including the press reports on the 50 m rule and two other fog-speed entries, are listed in `submission/idea.pdf`.

The code uses only the Python standard library and plain web code. The product uses no AI model. An AI assistant did most of the research, code and drafting, under the entrant's direction.

## Files

- `card.py`: the card and stopping distances
- `build.py`: the backtests and the page builder
- `selfcheck.py`: the check of the core calculation
- `page.html`: the page source. `index.html` is the built page with data and font inside
- `og.png`: the link preview picture, taken from the page by `docs/render.js`
- `submission/`: idea document, deck and a sample printed order
- `docs/`: the demo video and the source of the two documents. Rebuilding those PDFs needs Playwright. Running the project does not
