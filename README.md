[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/iiinaul1025/news-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/iiinaul1025/news-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# The World in One Day — Saturday 5 December 2026

A dense, illustrated newspaper front page (1024×1024 PNG) summing up the
world news of Saturday 5 December 2026 in 29 stories. Every scene is drawn
with PIL shapes and every line typeset by program — no photographs, no
stock art.

![Front page for 5 December 2026](news_20261205.png)

## What the page shows

- **Lead — Reko Diq, Pakistan:** the siege of Barrick Mining's copper-gold
  camp ends with 16 dead (8 hostages, 7 gunmen, 1 soldier) and 950+ workers
  secured, with a drawn terraced pit, camp blocks and crane.
- **Fort Hood, Texas:** the first US military execution in 65 years —
  Nidal Hasan, executed by firing squad at 1.17pm.
- **Strait of Hormuz:** Tehran offers no exceptions to reopen the strait;
  a US F-16 down, a drone-boat rescue, tankers hit off Fujairah.
- **Five illustrated stories:** the Fujian tunnel fire (26 dead), strikes
  on Kyiv and the Kaniv dam, the Sarov nuclear-centre blast (5 dead),
  rain flooding Gaza's tent camps, and the Gambia voting with marbles.
- **Markets & Machines:** Bitcoin below $41,000 with a falling chart,
  S&P 500 and Nasdaq down, Nvidia's closed-door testimony, US jobs,
  Brent, gold, and TSMC's $265bn Arizona bet.
- **Science / health / climate:** Tianwen-2 sampling asteroid 2016 HO3,
  Gaia's 2-billion-star map, Martian crater glaciers, 40,000-year-old
  ivory birds, generic lenacapavir reaching Zambia, and a record El Niño.
- **The Briefs:** Tunisia, Nigeria, Papua, Washington, Davos, Havana,
  New Delhi.
- **Sport & finale:** Chelsea 3–0 Liverpool, Isack Hadjar's first F1 pole,
  Irish women beating Poland, and Zagreb's dachshund Christmas parade.

Sources are listed in the page footer and story-by-story in
[SOURCES.md](SOURCES.md).

## How to run

```sh
python3 main.py     # validates the PNG is 1024x1024, copies it to /output/entry.png
python3 render.py   # regenerates news_20261205.png from scratch (needs Pillow)
```

`main.py` uses only the standard library and falls back to
`./output/entry.png` if `/output` is not writable. `render.py` is
deterministic: two runs produce byte-identical PNGs.
