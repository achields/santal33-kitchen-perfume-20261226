# Santal 33 at the Kitchen Table — beginner perfume recipe

[![make.fun · u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/achields/santal33-kitchen-perfume-20261226/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/achields/santal33-kitchen-perfume-20261226/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Entry for the Make.fun competition:
https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce

`main.py` writes one beginner DIY perfume recipe (inspired by the publicly
known Santal 33 notes: sandalwood, cardamom, iris, violet, ambrox, leather,
papyrus, cedar) to `/output/entry.txt`. The recipe gives grams per ingredient
for a 100 g batch (summing to exactly 100.0 g), mixing and maceration steps,
a 4-week curing time, and a patch-test safety warning, in 999 characters
(gate: 1–1000).

## Run

```
python3 main.py
```

Writes `/output/entry.txt`, or `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set. The script self-verifies before writing: length
within the gate, ingredient grams summing to 100.0, all eight notes present,
and the patch-test warning included. It prints a short OK line with the
character count.

No dependencies beyond the Python 3 standard library.
