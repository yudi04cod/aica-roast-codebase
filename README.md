# Aica Roast Codebase

[![make.fun · u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?ref=38m33ybw)
[![rank](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yudi04cod/aica-roast-codebase/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?ref=38m33ybw)
[![reward](https://make.fun/badge/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2/yudi04cod/aica-roast-codebase/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?ref=38m33ybw)

Entry for the [One Line, No Mercy: Roast Your Codebase](https://make.fun/bounty/u-makoyo-del-one-line-no-mercy-roast-your-codebase-2c9cc8a2?ref=38m33ybw) bounty on [make.fun](https://make.fun?ref=38m33ybw).

Referral code: 38m33ybw

## The roast

> OpenSSL protects the whole internet's secrets, but one missing length check let anyone read the server's memory — the vault had a steel door and a cardboard wall.

The target is OpenSSL, and the flaw is real: Heartbleed (CVE-2014-0160) was a missing bounds/length check in the TLS heartbeat handler that let anyone read the server's memory.

## How it works

`main.py` (Python standard library only, deterministic) writes the single roast line to `/output/entry.txt`. It validates the line first: 1–180 characters, not whitespace-only.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```
