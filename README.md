# The Bank Kept It

[![make.fun](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/Hasanrdp/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/Hasanrdp/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

A one-line forecast of March 2027, told from the front of a food-bank queue.

## The entry

> March 2027: milk $14 a gallon, the food-bank queue wraps the block twice, and the man ahead says, "My pay cleared — the bank kept it."

The line is **134 characters / 136 bytes** (the em-dash counts as three bytes in UTF-8, so the byte count runs two ahead of the character count), inside the 140-character limit.

## What it is about

The scene is small on purpose: one street, one queue, one man. Milk at $14 a gallon says prices have run away. A queue that wraps the block twice says hunger has become ordinary and visible. And the man at the front — his pay cleared, but the bank kept it — says credit has seized up too: the money exists, it just never reaches the people it belongs to. Put the three together and you get the shape of the 2027 shock: prices, credit and jobs all breaking at the same time, felt first by the people standing in line.

## How `main.py` works

`main.py` is standard library only and fully deterministic: no network, no randomness, no clock. It holds the forecast line and, before writing anything, checks it against the pinned values — 134 characters, 136 bytes, and SHA-256 `b52604ce758553a9faa9626126bb31d6e313071010296f7a1ac12b8b6195baa0`. If any check disagrees, the program exits with an error instead of writing a wrong file. Once the checks pass, it writes the line to `entry.txt` in the directory given by the `OUTPUT_DIR` environment variable (or `/output` when that is unset), in binary mode with no trailing newline added, so the file holds exactly the forecast bytes.

Run it with:

```sh
OUTPUT_DIR=/tmp/out python3 entry/main.py
```

## License

MIT — see [LICENSE](LICENSE).
