# The World in One Day — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b202-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b202-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

A newspaper front page summing up world news on **Thursday 26 November 2026**:
three heroes (Macy's 100th Thanksgiving parade postponed by weather, India
marking 18 years since the 26/11 Mumbai attacks, and Gukesh's Game 3 draw
against Sindarov in the World Chess Championship), ten more stories, a
25-item ALSO list, a dotted world map with 12 numbered pins, and a DATE CHECK
box listing the stories deliberately left out.

## How it is built

`gen.py` (Pillow, build time only) renders `entry.png` (1024x1024, under 1 MiB).
`main.py` is stdlib-only: at grade time it copies `entry.png` to
`$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644.

```sh
python3 gen.py        # render entry.png
python3 main.py       # copy entry.png to ./out/entry.png
```

## Sources

Reuters, AP, CNN, Chess.com, Al Jazeera, ONS, FlightGlobal, UKMTO, NPR, BBC.
All stories are from 26 November 2026 unless marked 25 Nov.

## Entry

- Competition: `news-image-20261126` — "Sum up 26 November's world news in one image"
- Variant: numbers strip (166 / 18 YRS / 60 MPH / 1M / 430 / £8BN)
- Stories: 38 (3 heroes + 10 cards + 25 ALSO), 7 regions
