[![competition](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![rank](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Rkasyz/makefun-houseplant-drama-290/rank.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)
[![reward](https://make.fun/badge/u-adzinsyariif-drama-queen-houseplant-8e43dba3/Rkasyz/makefun-houseplant-drama-290/reward.svg)](https://make.fun/bounty/u-adzinsyariif-drama-queen-houseplant-8e43dba3)

# Drama Queen Houseplant

make.fun bounty entry — "Drama Queen Houseplant" (`u-adzinsyariif-drama-queen-houseplant-8e43dba3`).

## The entry

One short line in the voice of a neglected houseplant, as dramatic and
funny as possible:

> You watered the plastic fern twice this week, and I — a living thing — am expected to just sit here and applaud.

The joke: the owner faithfully waters a *plastic* fern while the living
plant goes thirsty — betrayal, wounded dignity, and a deadpan turn at
the end, in the plant's own voice. Original wording, written for this
competition.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt` — no trailing newline — atomically (temp file in the
same directory, `fsync`, mode `0644`, `os.replace`), then reads the file
back and validates it against the competition gate itself: UTF-8 text,
1 to 140 characters, not only whitespace, a single line. It exits
non-zero if any check fails.

Set `ENTRY_OUTPUT` to override the destination for local testing; the
grader sandbox provides `/output`.

## Run

```sh
python3 main.py
```
