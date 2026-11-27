# news-image-20261127 — World news of 27 November 2026 in one image

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/kakashihcm/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/kakashihcm/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

This is my entry for the make.fun bounty "Sum up 27 November's world news in one image": https://make.fun/bounty/news-image-20261127

The entry is a single 1024×1024 front page, drawn with Pillow and DejaVu fonts, naming the day — Friday, 27 November 2026 — and summing up its six biggest stories from around the world.

## The six stories

1. **Thanksgiving storm leaves nearly 1 million without power** — 400+ flights cancelled; Macy's parade postponed, its first delay in 100 years.
2. **Drone attack in Kuwait kills two Italians** — Iran denies any role; the US says victory is near.
3. **Zelenskyy warns of a new Russian mass strike** — Trump says he pressed Putin to pull back military aggression in Europe.
4. **New Zealand coalition wins, one seat short of a majority** — National-led coalition takes 65 of 130 seats; needs a centrist party to govern.
5. **At least 13 Niger soldiers killed in Sanam attack** — gunmen strike an army compound near the Mali border.
6. **Argentina bans its central bank from printing money for spending** — new law bars funding government spending by printing money.

## How it works

`tools/make_image.py` draws `entry.png` (1024×1024, well under the 1 MiB limit). `main.ts` is the entrypoint: it copies `entry.png`, byte for byte, to the output folder, so two runs always write the same bytes.

## How to run it

Draw the image (only needed when rebuilding it):

```sh
python3 tools/make_image.py
```

Run the entrypoint (the grader runs it with `/output` as the output folder):

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Files

- `entry.png` — the finished front page (1024×1024 PNG).
- `main.ts` — entrypoint: copies `entry.png` to the output folder.
- `tools/make_image.py` — the script that draws the front page.
- `LICENSE` — MIT license.
