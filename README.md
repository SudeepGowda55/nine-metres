# Nine Metres

Fog speed limits in India are fixed for the season. Nine Metres lets a highway patrol turn the lane dashes it can see into the speed to post, with no sensor and no phone app.

Entry for the Road Safety Innovation Challenge and Hackathon 2027 (IIT Madras). Theme: Safer Speeds on Rural Roads and Highways. First place to use it: the Yamuna Expressway, Greater Noida to Agra.

**Nobody has yet tested a person counting dashes in real fog for this project.** Software cannot prove that step. It is the first job of a pilot.

## Run it

You need Python 3 (run on 3.9 and 3.12). There is nothing to install, no key and no network.

```
python3 build.py       # runs every backtest, writes results.json and index.html (about 10 seconds)
python3 selfcheck.py   # checks the card and one reading worked by hand
```

Then open `index.html` in a browser. It is already built, so you can also open it straight away. It has three screens:

- **The road.** Drag the fog and see the dashes, the speed the card gives and the posted 75. The road is a drawing, not footage.
- **Make the order.** Fill in a road and print a draft order, the card in English and Hindi, and a watch roster with a log. Every sheet is marked as a draft for the authority to review.
- **Does it hold up?** Every test below, failures beside successes.

## The card

| Whole dashes seen, not counting the nearest | Seen, at least | Highest speed to post |
|---|---|---|
| 14 or more | 126 m | 75 km/h, keep the order |
| 10 to 13 | 90 m | 60 |
| 8 to 9 | 72 m | 50 |
| 5 to 7 | 45 m | 40 |
| 4 | 36 m | 30 |
| 3 or fewer | under 36 m | hold traffic |

- **Five or fewer:** the crew cannot confirm 50 m, so the operator's own below-50 m halt or convoy rule applies, whatever the card shows.
- **Skip the nearest dash.** If you count it, five dashes can mean only 39 m. If you skip it, five whole dashes always mean at least 45 m.
- **Nine metres is a default.** It is the IRC:35-2015 standard (3 m mark, 6 m gap), not a survey of any road. Count dashes between two distance stones in clear weather and enter the result.
- **Do not count past 13.** At 117 m a dash is about one arcminute tall from a car, near the limit of eyesight. For higher rows use a roadside marker at a known distance.

## What we measured

We replayed airport visibility records from November to February, winters 2022-23 to 2025-26. An airport stands in for the road. A fog reading is one below 120 m, the distance 75 km/h needs. "Unsafe" means the posted speed needs more road than the reading showed. These tests check the idea of measuring on the spot. They do not test dash counting. They give the crew the highest count the distance allows, and a real count can be one lower.

**Must the reading be local?** The rule was fixed before the first run.

| Site | Next airport | Live feed from it: unsafe | Local reading, 30 min old: unsafe | Fog readings |
|---|---|---|---|---|
| Delhi | Jaipur, 235 km | 99% | 19% | 695 |
| Lucknow | Varanasi, 285 km | 59% | 14% | 551 |
| Amritsar | Chandigarh, 200 km | 84% | 12% | 213 |
| Varanasi | Lucknow, 285 km | 67% | 14% | 459 |
| Patna | Gaya, 90 km | 73% | 29% | 92 |
| Agra | Delhi, 180 km | 86% | 10% | 42 |
| Chandigarh | Amritsar, 200 km | 49% | 20% | 35 |

The local column is the same airport sensor half an hour earlier, so it is the best case for a patrol. A closer feed could do better than these. Delhi's two airports, 12 km apart, could not be scored: the smaller one had no fog readings in the shared hours.

**The baseline: a plain lower limit.** Added after we saw the first test.

| Site | Flat 60: unsafe | Flat 30: unsafe | Local: unsafe | Clear readings slowed by local | Fog readings |
|---|---|---|---|---|---|
| Delhi | 64% | 21% | 19% | 0.4% | 711 |
| Lucknow | 78% | 18% | 15% | 0.4% | 796 |
| Amritsar | 84% | 60% | 13% | 0.9% | 2347 |
| Varanasi | 77% | 22% | 15% | 0.5% | 514 |
| Patna | 30% | 0% | 30% | 0.2% | 199 |

A flat limit slows every clear reading. At Patna, flat 30 is safer than the local reading. Flat 30 fails only below 30 m, because a limit cannot hold traffic. A flat 75 is unsafe in every fog reading by definition, so it is not scored.

**When to watch.** Share of fog readings inside the watch hours, with the share of winter hours watched in brackets.

| Site | 22:00 to 10:00, 15 Dec to 15 Feb | Hour table from earlier winters | Roster uses |
|---|---|---|---|
| Delhi | 92% (26%) | 86% (21%) | plain rule |
| Lucknow | 93% (25%) | 95% (29%) | plain rule |
| Amritsar | 72% (27%) | 89% (47%) | hour table |
| Varanasi | 86% (23%) | 87% (24%) | plain rule |
| Patna | 92% (26%) | 81% (16%) | plain rule |
| Jaipur | 97% (26%) | 3% (1%) | plain rule |

## Where it fails

- **At night.** 47 to 65% of fog readings fall between 18:00 and 07:00. Reflective paint may be visible further than a dark vehicle. This table shows the unsafe share if night counts read 1.6 times too far. The 1.6 is an assumption. Six dashes off is the provisional default on the card, chosen after seeing this table. It does not show that the card works at night. If a pilot cannot make night counts reliable, use the card in daylight fog only.

| Site | Nothing off | 2 off | 4 off | 6 off | True count |
|---|---|---|---|---|---|
| Delhi | 60% | 41% | 27% | 17% | 18% |
| Lucknow | 58% | 34% | 17% | 13% | 15% |
| Amritsar | 31% | 23% | 15% | 11% | 13% |
| Varanasi | 53% | 34% | 17% | 12% | 14% |
| Patna | 84% | 70% | 47% | 30% | 30% |

- **In rain.** The card does not apply. It was not designed or tested for rain or spray.
- **On rural roads with faded or missing lines, and on ramps and junctions.** There is nothing reliable to count. The card is for marked, divided highways.
- **Between readings.** Even a perfect local reading leaves 10 to 29% of fog readings with an unsafe speed, because fog thickens within 30 minutes.
- **Small miscounts are hidden, not harmless.** Airport readings cluster at 0, 48 and 97 m, so the tests cannot show the effect of a one-dash error.
- **The Hindi card** has not been checked by a native reader.

We make no estimate of lives saved.

## Who runs it, and what it costs to keep running

The patrol crews and control room of the road operator run it, under an order from the road authority. For the Yamuna Expressway those are Jaypee Infratech and YEIDA. Neither has seen or approved this.

- Each October, one person regenerates the order, card and roster.
- In watch hours, crews count every 30 minutes from a moving or protected vehicle, never on foot in the lane. The control room changes the sign.
- The running needs are printing, flip boards where there is no electronic sign, lane paint upkeep and patrol time. We quote no rupee figure because we have no sourced one.
- The pilot compares counts with a measured distance or a visibility meter, by day and at night, and sets the night margin from that.

## Data, sources and credits

| What | Source | Terms |
|---|---|---|
| Airport visibility, bundled in `data/` | [Iowa Environmental Mesonet](https://mesonet.agron.iastate.edu/request/download.phtml), Iowa State University | Public domain, credited. Trimmed to November to February, time in IST, visibility in statute miles |
| Stopping distances at 40, 60, 80 and 100 km/h | [IRC:SP:84-2014](https://law.resource.org/pub/in/bis/irc/irc.gov.in.sp.084.2014.pdf), Table 2.7. The [2019 edition](https://law.resource.org/pub/in/bis/irc/irc.gov.in.sp.084.2019.pdf) has the same values | Quoted |
| Stopping distance at 30 km/h | [IRC:66-1976](https://law.resource.org/pub/in/bis/irc/irc.gov.in.066.1976.pdf), Table 1 | Quoted |
| Lane dash cycle | [IRC:35-2015](https://law.resource.org/pub/in/bis/irc/irc.gov.in.035.2015.pdf), clause 4.7.1 and Table 4.4 | Quoted |
| Fog deaths | [Road Accidents in India 2025](https://morth.gov.in/backend/documents/uploaded/Road%20Accidents%20in%20India%202025.pdf), Table 3.8 and Annexure 25 | Cited |
| Typeface | [Anek](https://github.com/EkType/Anek) by Ek Type | SIL Open Font License, in `assets/OFL.txt` |

Speeds between the IRC rows are linear, and distances are rounded up to whole dashes. The other sources, including the press reports on the 50 m rule, are listed in `submission/idea.pdf`.

The code uses only the Python standard library and plain web code. The product uses no AI model. An AI assistant helped with research, code and drafting.

## Files

- `card.py`: the card and stopping distances
- `build.py`: the backtests and the page builder
- `selfcheck.py`: the check of the core calculation
- `page.html`: the page source. `index.html` is the built page with data and font inside
- `submission/`: idea document, deck and a sample printed order
- `docs/`: source of the two documents. Rebuilding those PDFs needs Playwright. Running the project does not
