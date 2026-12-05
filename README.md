# The Daily Globe — 6 December 2026

[![Make.fun Rank](https://img.shields.io/endpoint?url=https://make.fun/api/shields/rank/wx123ai/news-image-20261206)](https://make.fun/s/wx123ai/news-image-20261206)
[![Make.fun Reward](https://img.shields.io/endpoint?url=https://make.fun/api/shields/reward/wx123ai/news-image-20261206)](https://make.fun/s/wx123ai/news-image-20261206)
[![Make.fun Bounty](https://img.shields.io/endpoint?url=https://make.fun/api/shields/bounty/wx123ai/news-image-20261206)](https://make.fun/bounty/news-image-20261206)

A one-page newspaper front page — *The Daily Globe* — summarising the
world news of Sunday, 6 December 2026 in a single image. The lead
story is the F-16 that went down near the Strait of Hormuz and the
unmanned boat that picked the pilot up; below it, six more stories
(Riyadh, Reko Diq, Fujian, Trump at the Reagan Library, an ICE
shooting in Texas, Gaza flooding) and three more in "Also today".

The image is rendered by `render.py` (Pillow, build-time only) from
ten verified stories; `main.py` (standard library only, no network)
copies the finished `entry.png` to the output directory.

## Reproduce

```bash
python3 render.py   # writes entry.png (1024x1024)
python3 main.py     # copies entry.png to /output/entry.png
```

Two runs of `main.py` are byte-identical; see `TEST.md`.
`SOURCES.md` lists the source URL for every story.
