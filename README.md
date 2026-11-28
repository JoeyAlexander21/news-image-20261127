[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/JoeyAlexander21/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/JoeyAlexander21/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the [make.fun bounty "Sum up 27 November's world news in one image"](https://make.fun/bounty/news-image-20261127) — $100 in USDC, shared by the top 50 entries.

# The World Today — 27 November 2026 in one image

Entry for the make.fun bounty `news-image-20261127`: sum up the world's
news of **Friday, 27 November 2026** in one image.

The image is a one-page newspaper front page (`entry.png`, 1024×1024,
~175 KB): a masthead with the date in a navy banner, a lead story with a
drawn illustration, nine featured stories in a 3×3 grid, a "World in
brief" strip with 20 more one-line stories, and a timeline strip.
Thirty verified stories in all, across 10 regions. Claims are attributed
("said / claimed / reported") and casualty figures use "at least".
It was drawn in code (PIL, see `build_image.py`) so all text is exact
and legible, and the result was inspected visually.

## Stories chosen (all happened or first reported on 27 Nov 2026)

| # | Story | Key facts on the page | Sources |
|---|-------|----------------------|---------|
| 1 | **Drone attack in Kuwait kills two Italians** (lead) | Two Italian technicians killed, two wounded; Syria & Saudi Arabia blame Iran, Iran denies it | Daily Summary of World 27 Nov, AP, Reuters |
| 2 | **US disables ship trying to run Iran blockade** | CENTCOM hit the Palau-flagged M/V Pacific Archer; crew unharmed; 15th vessel disabled since the blockade began | Reuters, AP, 27 Nov |
| 3 | **Zelenskyy warns of new Russian mass strike** | Overnight missiles on Kyiv wounded seven; Trump said he pressed Putin to pull back | Daily Summary 27 Nov, AP, BBC |
| 4 | **EU leaders fail to agree €45bn Ukraine loan** | After 12+ hours, no deal on the loan nor the 2028–2034 budget; 24 of 27 backed it | AP, 27 Nov |
| 5 | **Thanksgiving storms leave nearly 1m without power** | Macy's parade postponed; 2,000+ flights delayed, 400+ cancelled | Daily Summary 27 Nov, AP |
| 6 | **At least 13 Niger soldiers killed in Sanam attack** | National Guard compound near the Mali border; 20 wounded | Reuters, Daily Summary 27 Nov |
| 7 | **NZ coalition falls one seat short of majority** | National-led coalition 65 of 130 seats; Luxon must negotiate with Opportunity | Daily Summary 27 Nov |
| 8 | **AFP takes platform offline after cyberattack** | AFP Forum offline after an attack that began 00:30 GMT | Daily Summary 27 Nov |
| 9 | **Hasina sets 16 Dec return to Bangladesh** | Ousted PM, 79, sentenced to death in absentia; Dhaka says she would be arrested at once | Daily Summary 27 Nov |
| 10 | **Argentina bars central bank from printing money** | Final approval; bank's job is the currency's value, not funding spending | Daily Summary 27 Nov |

World in brief (20 more): Samra demolitions (West Bank); Pakistan & Turkey
pledge support for Saudi Arabia; Lebanon UNIFIL proposal; Gaza strikes
killed 10; coalition destroyed 50 Houthi targets; two tankers hit near
Oman/Dubai; Zaporizhzhia lost external power again; North Korea paused arms
deliveries to Russia; India-US trade deal near; Ebola 12,021 in Congo;
Borgu clashes killed 74 (Nigeria); UN hunger warning for 16 hotspots;
Rio the panda turns one (Indonesia); Hernandez de Cos to lead the ECB;
8 migrants died off the Canary Islands; Taiwan rally; UK DWP offline;
South Korea repatriates North Koreans; Russian border guards leave Armenia;
Mexico protests a DEA tip line.

Deliberately **not** included: stories from the 26 Nov edition (Cairo
tanker fire, Guinea-Bissau election delay, Jazan refinery death, Hormuz
mine claims) — those are 26 Nov news, not 27 Nov.

## Files

- `main.ts` — Node 22, standard library only. Copies `entry.png` to
  `/output/entry.png` (or `$MAKEFUN_OUTPUT_DIR/entry.png`). No network,
  deterministic.
- `entry.png` — the image (1024×1024 PNG).
- `build_image.py` — the generator that drew `entry.png` (PIL only).
  Re-run with `python3 build_image.py` to regenerate it identically.
- `LICENSE` — MIT (from the kit's `init`).

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# check: out/entry.png is a 1024x1024 PNG under 1 MiB
```

Run it twice and compare sha256 — both runs must write identical bytes.
