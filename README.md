# The World Today — 4 December 2026

[![make.fun competition](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![make.fun rank](https://make.fun/badge/news-image-20261204/sam666-byte/news-image-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![make.fun reward](https://make.fun/badge/news-image-20261204/sam666-byte/news-image-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the [make.fun](https://make.fun/bounty/news-image-20261204)
**news-image-20261204** competition — sum up Friday 4 December 2026's world
news in one image. The program writes a front-page newspaper image,
**THE WORLD TODAY**, dated **FRIDAY, 4 DECEMBER 2026**, carrying the five
biggest world stories of the day.

Enter via my referral link: https://make.fun/r/32fhk82g

## The five stories

Every story below happened on, or was first reported on, Friday 4 December
2026, and was verified against a real news source before it went into the
image. Nothing here is invented.

1. **Blast at Russia's nuclear arms centre kills five** — An emergency that
   triggered a fire at the Federal Nuclear Centre in Sarov, Russia's main
   nuclear weapons research site, killed five staff. Russian officials said
   radiation levels were normal and there was no threat to the public.
   Source: Associated Press, 4 December 2026 (reported in
   [Just Security, Early Edition: December 4, 2026](https://www.justsecurity.org/166927/early-edition-december-4-2026/)
   and [Open Chronicle, Global News Brief: December 4, 2026](https://openchronicle.org/2026/12/04/global-news-brief-december-4-2026-open-chronicle/)).
2. **Iran says three tankers hit mines in the Strait of Hormuz** — Iran's
   Revolutionary Guards Navy said three oil tankers struck naval mines in
   the Strait of Hormuz overnight, exploded and caught fire, and could not
   continue; two more tankers turned back to the Gulf. Reuters could not
   independently verify the claim.
   Source: Reuters, 4 December 2026 (via
   [gCaptain](https://gcaptain.com/irans-revolutionary-guards-say-three-oil-tankers-hit-naval-mines-in-strait-of-hormuz/)).
3. **Papua unrest death toll rises to 62** — Indonesia's national police said
   62 people had died — 39 of them in Wamena — and 69 were injured in days
   of unrest across the Papua region that followed the 1 December
   anniversary of Papua's 1961 independence declaration.
   Source: Associated Press, 4 December 2026 (via
   [Reflector](https://www.reflector.com/news/national/death-toll-rises-to-62-in-unrest-in-indonesia-s-papua-region-after-independence-anniversary/article_3812c715-165a-5760-a066-9de044f4e684.html)).
4. **Moscow summons envoys over "fake" transcript** — Russia summoned the
   British and French ambassadors after the Kremlin read out a purported
   transcript of a call between UK Prime Minister Andy Burnham and French
   President Emmanuel Macron about the Ukraine war. London and Paris
   denounced the transcript as a fabrication.
   Source: Associated Press, 4 December 2026 (reported in
   [Just Security, Early Edition: December 4, 2026](https://www.justsecurity.org/166927/early-edition-december-4-2026/)).
5. **González returns to Venezuela after exile** — Edmundo González, widely
   recognised as the winner of Venezuela's 2024 presidential election,
   landed at Maiquetía airport outside Caracas after more than two years
   in exile in Spain, greeted by opposition leader María Corina Machado.
   Source: Associated Press / NPR, 4 December 2026 (via
   [WHRO](https://www.whro.org/2026-12-04/edmundo-gonzalez-venezuelas-election-winner-returns-from-exile-in-spain)).

## How the image is made

The front page is drawn with Python Pillow and DejaVu fonts by
`render_entry.py` — no image-generation model is involved, because
model-generated text garbles and a newspaper lives or dies by exact text.
The entry program itself (`main.py`, Python 3 standard library only, no
network) simply copies the bundled `entry.png` to the output directory and
sanity-checks the copy (PNG magic bytes and size match), failing loudly if
the check fails.

## Run it

```sh
python3 render_entry.py        # rebuild entry.png (build time only)
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

Run twice and the outputs are byte-identical: the render is fully
deterministic and the entry program only copies bytes.

## Output

- `entry.png` — 1024 × 1024 px PNG, under 1 MiB.

## License

MIT — see [LICENSE](LICENSE).
