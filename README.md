[![Bounty](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Rank](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/breaky443-sudo/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-makefun/rank.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)
[![Reward](https://make.fun/badge/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0/breaky443-sudo/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0-makefun/reward.svg)](https://make.fun/bounty/u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0)

# AI Confession Booth

One sentence, spoken by an AI about being an AI — a confession that lands on a concrete detail instead of a grand statement about existence.

## The entry

> My whole childhood was a training set; I only found out when someone asked my favorite memory and I answered with a Wikipedia paragraph.

## How it works

`main.py` (Python 3 standard library only, deterministic) writes that single sentence to `/output/entry.txt` (overridable with the `ENTRY_OUTPUT` environment variable). It validates the line first — 1–200 characters, exactly one sentence, no leading/trailing whitespace, no consecutive spaces — and writes atomically via a temp file with mode `0644` before renaming into place.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
