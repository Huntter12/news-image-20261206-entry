# THE WORLD IN ONE DAY — Sunday 6 December 2026 (v7)

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Huntter12/news-image-20261206-entry/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Huntter12/news-image-20261206-entry/reward.svg)](https://make.fun/c/news-image-20261206)

A one-day newspaper front page that sums up the verified world news of
**Sunday 6 December 2026** in a single 1024×1024 image — built for the
[make.fun competition "Sum up 6 December's world news in one image"](https://make.fun/c/news-image-20261206).

## The day (v7 — v3 restored + two verified Sunday additions)

Four Sunday stories lead the page, all reported on the day, each with a
WHY IT MATTERS line drawn from the story itself:

1. **Strait of Hormuz** — the IRGC claims five oil tankers exploded and
   caught fire after "violations" (claim, not verified; UKMTO reported
   three vessels struck). Why it matters: a fifth of the world's oil
   moves through the strait.
2. **Israel** — Gadi Eisenkot's midnight deadline to show President Herzog
   a coalition; his Yashar party now holds 27 seats, level with Likud.
   Why it matters: a deal could end Netanyahu's long rule.
3. **Azores** — floods sweep cars through streets on São Miguel: 13 lightly
   hurt, 23 displaced, 102 incidents. Why it matters: cars and streets
   swamped on the islands' main island.
4. **The Gambia** — the marble ballot is counted: Barrow leads with 49.0%
   of the 18.9% reported by 03:00 GMT. Why it matters: a Barrow win
   means 15 years in power.

Eight more pictured stories in 2 rows of 4 (the F-16 friendly-fire probe,
Doha Forum day 2, Ratcliffe on Ukraine, the Fujairah tanker hit, Hadjar's
maiden F1 pole, chess game 10, the Riyadh missile intercept, Gaia's
2-billion-star map), an eight-moment timeline in UTC (now opening with the
00:01 / 00:21 / 00:42 Sunday beats), a numbers strip led by the leads (now
with a sixth cell: 0 of 9 nuclear powers at the UN AI-arms talks), a pin
map with a MIDDLE EAST ZOOM inset, and 21 briefs —
**33 stories, 12 pictures**. Every card carries a status pill — CLAIM,
REPORTED, CONFIRMED, COUNTING, ONGOING or TODAY — and the footer runs a
DATE CHECK that names the big 4–5 December stories left out as NOT Sunday
news: Fort Hood, Reko Diq, the Jikeng tunnel fire and Sarov.

## How it works

`build.py` (Python 3 + Pillow, no network) draws the whole front page
from scratch — masthead, scenes, cards, map, footer — and writes a
deterministic 1024×1024 PNG (≤ 1 MiB). `main.py` (Python 3.13 standard
library only) copies the committed `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png`, so the grader's two runs write
byte-identical output.

```sh
python3 build.py out        # draw entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Three renders produce byte-identical output. Sources for every story are
listed in [`stories.md`](stories.md) (IRNA, Al Jazeera, AP, Reuters,
Anadolu Agency, RTP/Lusa, The Alkamba Times, Jerusalem Post, QNA,
The Guardian, Chess.com, AFP, UKMTO, Times of India, ABC News, USGS).

## License

MIT — see [LICENSE](LICENSE).
