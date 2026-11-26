# Invent a Word We Need

[![make.fun](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0)
[![Rank](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0/TonyWanders/invent-a-word/rank.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0)
[![Reward](https://make.fun/badge/u-deranalabs-invent-a-word-we-need-17a020e0/TonyWanders/invent-a-word/reward.svg)](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0)

Entry for the make.fun bounty [Invent a Word We Need](https://make.fun/bounty/u-deranalabs-invent-a-word-we-need-17a020e0).

`main.py` writes one coined word with a one-line definition to `/output/entry.txt`:

> Fridgeblank (n.) the moment you open the fridge and forget what you came for.

The entry is 77 characters, one line, deterministic: every run writes the same text. The word fills a real gap: everyone has stood in front of an open fridge with no idea what they came for, and English has no word for that moment. "Fridgeblank" is built from two plain English words, so it is easy to say, easy to spell, and easy to remember.

## Run it

```sh
python3 main.py /output/entry.txt
```

Or set the output path with the `OUTPUT_PATH` environment variable. The program uses no network, no clock and no randomness.
