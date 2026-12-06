# THE WORLD IN ONE DAY — Sunday 6 December 2026 (v6)

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Huntter12/news-image-20261206-entry/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Huntter12/news-image-20261206-entry/reward.svg)](https://make.fun/c/news-image-20261206)

A one-day newspaper front page that sums up the verified world news of
**Sunday 6 December 2026** in a single 1024×1024 image — built for the
[make.fun competition "Sum up 6 December's world news in one image"](https://make.fun/c/news-image-20261206).

## The day (v6 — mirror #1's mids + strip)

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

Eight more pictured stories in 2 rows of 4 (India's seven states
ratifying the women's quota law, South Australia baking at 46°C, the
US admiral calling China's orbital weapon test "brazen", AI models
finding encryption flaws, Modi's Ottawa trade deal "close", Hadjar's
maiden F1 pole, Hezbollah backers blocking Beirut roads for a fifth
day, Machado's convoy hit in Venezuela),
a six-moment timeline in UTC (00:01 IRGC tanker claim, 00:21 Azores
flood videos, 00:42 Eisenkot +6 MKs, 03:00 Barrow 49%, 13:00 F1
finale, 21:59 Eisenkot deadline), a six-figure numbers strip (0 of 9
nuclear powers at UN AI talks, $45bn US munitions gap and 20 Indian
sailors dead this year joining the 5 tankers, 27–27 and 7 states), a redrawn
recognisable world map with numbered pins and a red-bordered MIDDLE
EAST ZOOM inset, and 21 briefs each carrying a source tag —
**33 stories, 12 pictures**. Every card carries a status pill — CLAIM,
REPORTED, CONFIRMED, COUNTING, ONGOING, TODAY or SCHEDULED — and the
footer runs a DATE CHECK that names the big 4–5 December stories left
out as NOT Sunday news: Fort Hood, Reko Diq, the Jikeng tunnel fire,
Sarov, Waltz named press secretary,
the Bethlehem tree lighting and the Man Utd bus blockade.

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
The Guardian, AFP, UKMTO, Times of India, ABC News, USGS, RTÉ).

## License

MIT — see [LICENSE](LICENSE).
