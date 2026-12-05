# One Day News: Friday 4 December 2026

- [![make.fun news image](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204)
- [![Rank](https://make.fun/badge/news-image-20261204/Thai-ji/one-day-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204)
- [![Reward](https://make.fun/badge/news-image-20261204/Thai-ji/one-day-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204)

This entry is a single image capturing the world news of Friday, 4 December 2026.

## Run

```sh
python main.py
```

Set `MAKEFUN_OUTPUT_DIR` to choose where the image is written; it defaults to `/output`:

```sh
MAKEFUN_OUTPUT_DIR=./dist python main.py
```

## Output

Writes `entry.png` at 1024x1024 into the output directory.

## Source

`entry.png` is drawn entirely in code (no image model): `python src/compose.py` re-renders it
with Pillow, using the bundled DejaVu fonts (DejaVu fonts license) and `src/land.geojson`
(Natural Earth, public domain) for the map.
