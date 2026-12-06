# THE WORLD IN ONE DAY — Sunday 6 December 2026

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/c/news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/Huntter12/news-image-20261206-entry/rank.svg)](https://make.fun/c/news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/Huntter12/news-image-20261206-entry/reward.svg)](https://make.fun/c/news-image-20261206)

A one-day newspaper front page that sums up the verified world news of
**Sunday 6 December 2026** in a single 1024×1024 image — built for the
[make.fun competition "Sum up 6 December's world news in one image"](https://make.fun/c/news-image-20261206).

## The day

Three outcomes lead the page, all resolved on the day:

1. **Fort Hood** — ex-Army Maj. Nidal Hasan executed by a 14-soldier firing
   squad, the first US military firing squad since World War II.
2. **Reko Diq, Pakistan** — eight hostages executed at Barrick's copper-gold
   mine; all seven gunmen killed, the rest rescued.
3. **Fujian, China** — 26 killed in the Jikeng expressway tunnel fire.

Ten more pictured stories (Hormuz F-16, MI6's Ukraine toll, Riyadh, China's
orbital weapon test, The Gambia's marble ballot, Bolton/Waltz, Nvidia, Sarov,
Abby Choi, Bolsonaro), a five-moment timeline, a numbers strip led by human
figures, a pin map, and 19 briefs — **32 stories, 13 pictures, 12 regions**.
Every card carries a status pill — RESOLVED, ONGOING, CLAIM, COUNTING or
REPORTED — and the footer runs a double date check: this paper is 6 December,
NOT 5 December, with the other days' stories named as excluded.

## How it works

`main.py` (Python 3.13 stdlib + Pillow, no network) draws the whole front page
from scratch — masthead, scenes, cards, map, footer — and writes a
deterministic 1024×1024 PNG (≤ 1 MiB) to `$MAKEFUN_OUTPUT_DIR/entry.png`.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Two runs produce byte-identical output. Sources for every story are listed in
[`stories.md`](stories.md) (Reuters, AP, CNN, Wall Street Journal, Xinhua /
CCTV, SPA, BBC, RTHK, AFP).

## License

MIT — see [LICENSE](LICENSE).
