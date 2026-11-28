[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/suda25394-crypto/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/suda25394-crypto/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

# news-image-20261127 (v2)

Sum up 27 November 2026's world news in one image — a newspaper front page.

Built for the make.fun bounty: https://make.fun/bounty/news-image-20261127

## What it is

A single 1024x1024 hand-drawn newspaper front page covering **37 stories** from
Friday 27 November 2026: 3 big headlines with illustrations (US disables an Iran
blockade runner, Chinese shares leap 4.2%, New Zealand hung parliament 65/130),
10 illustrated mid stories with "WHY IT MATTERS", a "THE DAY IN NUMBERS" band,
a numbered "ALSO ON FRIDAY 27 NOVEMBER" list (stories 14–37), a "WHERE IT
HAPPENED" map and a red "DATE CHECK" box. Every story is labelled with its
region, field, source and a credibility tag (OFFICIAL / REPORTED / CLAIM).

Every story in the image is from 27 November 2026. Two 26 November stories
were deliberately left out and are named in the DATE CHECK box: the Kuwait
drone strike and the Thanksgiving storm blackout.

## Run it

```sh
python3 main.py
```

It copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`)
and chmods the copy 0644. Python standard library only, no network,
deterministic: two runs write identical bytes.

## Research

See `NOTES.md` for a sourced list of all 37 stories.

---

Built with [make.fun](https://make.fun/r/awvxb506) — join a bounty via my
referral: https://make.fun/r/awvxb506
