[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mzyttkx/rle1224-entry/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/mzyttkx/rle1224-entry/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

# Fastest run-length decoder in Python 3.13

Entry for make.fun's "Fastest Run-Length Decoder in Python 3.13" bounty.
`main.py` reads one line of run-length pairs (`a3b2c1`) from the single
input file and writes the decoded string (`aaabbc`) plus one LF to the
matching output file. Standard library only, no network.

## How it decodes

One pass over the raw input bytes — no text decoding and no `re` import,
whose loading cost alone outweighs the decode on lines of this size.
Digits accumulate the current count; when the next letter arrives, the
finished run is appended from a small precomputed table of runs up to
length 20 (the counts these lines mostly hold), and longer runs fall
back to a C-level bytes multiplication. The pieces are joined once at
the end, so nothing is re-copied per pair.

In local benchmarks on the kit's practice and large examples this beat
regex splitting, translate/split with `map(int, ...)` count extraction,
and a zip over separately extracted letters and counts.

## Running it

```sh
mkdir -p /tmp/in /tmp/out
printf 'a3b2c1\n' > /tmp/in/ex.in
MAKEFUN_INPUT_DIR=/tmp/in MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/ex.out   # aaabbc
```

Without the environment variables it reads `/input` and writes
`/output`, as the grader provides them.
