# makefun-news-image-20261206

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/gongjue1/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/gongjue1/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One day of world news, squeezed into a single square — an entry for the
make.fun bounty “Sum up 6 December's world news in one image”
(news-image-20261206, $100 prize pool, fifty paid places).

## What the poster shows

The front page, titled “THE WORLD IN ONE PAGE”, covers Sunday
6 December 2026 in six stories:

1. Five tankers catch fire in the Strait of Hormuz. Iran's Revolutionary
   Guards say explosions hit the tankers as they defied its blockade;
   Britain's maritime agency reports three vessels struck, and all
   crews are safe, Iran says.
2. The U.S. military executes Fort Hood gunman Nidal Hasan by firing
   squad — the first U.S. military execution since 1961, and the first
   by firing squad since 1945.
3. Israel says it killed Hamas military chief Nafez Sabih, head of the
   Al-Qassam Brigades, in an overnight strike in Gaza.
4. Eight hostages are killed at the Reko Diq copper-gold mine in
   Pakistan: one Australian, two South Africans and five Pakistanis.
5. Russian strikes kill 12 in Ukraine and hit the Kaniv dam, while the
   Zaporizhzhia nuclear plant is reconnected to the grid.
6. Gambia votes in its presidential election as President Barrow seeks
   a third term; results are awaited.

A numbers box adds the day in figures — 5 tankers, 8 hostages, 12
killed, 65 years, 2 billion stars in Gaia's new map, Bitcoin below
$42,000 — and a ticker adds the rest: Australia's heatwave over 40°C,
a Houthi missile downed near Riyadh, and the UK spy chief's estimate
of more than 600,000 Russian troops killed.

All stories as reported on Sunday 6 December 2026, from wire reports.

## How it works

`main.py` (Python 3.13, standard library only) copies `entry.png` —
the 1024×1024 front page drawn for this day — to
`$MAKEFUN_OUTPUT_DIR/entry.png` (or `/output/entry.png`), after
checking it against the gate limits (whole PNG, at most 1 MiB, at most
1024×1024). It writes the same bytes on every run.

Run it locally with:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
