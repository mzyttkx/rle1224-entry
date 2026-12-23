#!/usr/bin/env python3
"""Fastest run-length decoder (Python 3.13, standard library only).

Reads the one file in $MAKEFUN_INPUT_DIR (default /input), holding one
line of run-length pairs such as ``a3b2c1`` (a lowercase letter a-z
followed by a positive decimal count), and writes the decoded string
(``aaabbc``) plus a single LF to the matching .out file in
$MAKEFUN_OUTPUT_DIR (default /output).

Method: one pass over the input bytes, never decoding text and never
importing ``re`` (loading it costs more than the decode itself on
these sizes). Digits accumulate the current count; when the next
letter arrives the finished run is appended from a small precomputed
table of runs up to length 20 -- the counts these lines mostly hold
-- and longer runs fall back to a C-level bytes multiplication. All
pieces are joined once at the end, so nothing is copied per pair.
In local benchmarks on the kit's practice and large examples this
beat regex splitting, translate/split with map(int, ...) counts, and
a zip over extracted letters and counts.
"""
import os

# _PIECES[c][k] == bytes([c]) * k for c in a..z and k in 0..20.
# A count above 20 indexes past the end and is built by multiplication
# in the except branch. _PIECES[97][0] is b"", which lets the loop
# flush the (empty) first run without a special case.
_PIECES = [None] * 97 + [
    [bytes((c,)) * k for k in range(21)] for c in range(97, 123)
]


def decode(data):
    pieces = _PIECES
    out = []
    append = out.append
    letter = 97
    row = pieces[97]
    count = 0
    for c in data:
        if c > 96:  # a letter a-z starts a new pair
            try:
                append(row[count])
            except IndexError:
                append(bytes((letter,)) * count)
            letter = c
            row = pieces[c]
            count = 0
        elif c > 47:  # a digit 0-9 extends the count (LF falls through)
            count = count * 10 + c - 48
    try:
        append(row[count])
    except IndexError:
        append(bytes((letter,)) * count)
    return b"".join(out) + b"\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + name, "rb") as f:
        data = f.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(out_dir + "/" + out_name, "wb") as f:
        f.write(decode(data))


if __name__ == "__main__":
    main()
