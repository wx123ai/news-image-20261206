# The Daily Globe — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/wx123ai/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/wx123ai/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A single newspaper front page that sums up the world news of Sunday,
6 December 2026. The front page leads with the F-16 that went down
near the Strait of Hormuz and the unmanned boat that rescued its
pilot, then covers six more stories — Riyadh, the Reko Diq mine, the
Fujian tunnel fire, Trump at the Reagan Library, an ICE shooting in
Texas, Gaza flooding — plus three shorter items under "Also today".
Ten stories in all, each one checked against reporting from 6
December 2026; every source is listed in `SOURCES.md`.

## How it is built

`render.py` draws the page with Pillow (build time only) and writes
`entry.png` at 1024x1024. `main.py` needs only the standard library:
it validates the PNG and copies it to the output directory the
grader names. Nothing in the entry uses the network, the clock, or
randomness.

## Run it

```bash
python3 render.py   # draws entry.png (1024x1024)
python3 main.py     # copies entry.png to /output/entry.png
```

Running either step twice gives byte-identical output; the checks are
written up in `TEST.md`.
