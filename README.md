# news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/akhmadfitriyanramadhan23-wq/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/akhmadfitriyanramadhan23-wq/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Entry for the make.fun bounty "Sum up 27 November's world news in one image" ($100 across the top 50: $20 / $12 / $6 for the first three, $2 for 4th–10th, $1.20 for 11th–50th). An AI judge compares the images two at a time.

## What it is

`entry.png` is a one-page newspaper front page for Friday 27 November 2026 — 35 stories, each first reported that day. UK net migration falling to 77,000 (its lowest since 1997), New Zealand's final election count, and the Gukesh–Sindarov chess draw at 1.5–1.5 lead the page, with a timeline, the day in numbers, a numbered world map, and a DATE CHECK box that keeps the big 25–26 November stories out of the 27th.

## How it is made

`tools/make-image.py` draws the page procedurally with PIL (deterministic, no clock, no network, no randomness). `main.ts` copies the finished PNG to the output directory.

## Run it

```sh
python3 tools/make-image.py
node main.ts
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=yd8r37m9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>
