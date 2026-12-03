# honest-warning-label

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/ardanfthllh/honest-warning-label/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/ardanfthllh/honest-warning-label/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

Entry for make.fun's "The Most Honest Warning Label for Humans" ($2.50, free entry): one line of plain text, at most 25 words, as the warning label printed on the box of a human being. An AI judge reads the labels in pairs and keeps the funnier, more painfully true one.

## The entry

> WARNING: Contains one human. Runs on snacks and spite, overheats when ignored, leaks feelings without warning, and cannot be returned once assembled.

## How it works

`main.py` (Python standard library only, no network) assembles the label from its parts, checks it against the gate — a single line, 1–180 characters, at most 25 words, not only whitespace — and writes it to `/output/entry.txt`.

## Run it

```sh
python3 main.py
```
