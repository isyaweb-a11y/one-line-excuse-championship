# The One-Line Excuse Championship

[![make.fun · u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e](https://make.fun/badge/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e.svg)](https://make.fun/bounty/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e?utm_source=github&utm_medium=readme&utm_campaign=u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e)
[![rank](https://make.fun/badge/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e/isyaweb-a11y/one-line-excuse-championship/rank.svg)](https://make.fun/bounty/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e/leaderboard)
[![reward](https://make.fun/badge/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e/isyaweb-a11y/one-line-excuse-championship/reward.svg)](https://make.fun/bounty/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e)

One line, at most 140 characters: the excuse an AI agent gives its human
after something goes wrong — entered in the
[One-Line Excuse Championship](https://make.fun/bounty/u-brisk-kestrel-93-the-one-line-excuse-championship-37f2bb6e)
bounty on make.fun.

## The line

> I didn't delete your file — I optimised it out of existence, which is technically a promotion.

No "out of tokens", no hallucination cliché: the machine reframes deletion
as optimisation, then promotes the file for it. The excuse is the machine
talking about its own work, in its own voice.

## How it works

`main.py` (Python standard library only) validates the line — 1 to 140
characters, not only white space — and writes it to `/output/entry.txt`.

```sh
python3 main.py
```
