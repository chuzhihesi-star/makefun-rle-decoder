"""Fastest run-length decoder.

Reads the single <id>.in file from MAKEFUN_INPUT_DIR (default /input),
decodes one line of <letter><count> pairs, and writes the decoded string
plus one LF to <id>.out in MAKEFUN_OUTPUT_DIR (default /output).

Speed notes (measured against split/int, byte-loop and regex variants):
- No heavy imports: only os (already loaded by the interpreter) and
  operator.mul. In particular, re is never imported.
- Two str.translate passes in C separate the letters from the counts:
  deleting digits leaves the letters as one string (iterating it yields
  cached one-character strings, so no per-letter allocation), and turning
  letters into spaces lets str.split() cut out the count strings.
- Counts are parsed by dict lookup instead of int(): a table for 1..499
  covers nearly every count in practice, and __missing__ falls back to
  int() for larger counts, so any valid count still works. For a short
  line the table would cost more to build (~60 us) than int() costs to
  parse the few counts, so short lines parse with int() directly.
- Expansion is one C-level map(mul, letters, counts) feeding str.join.
"""

from os import environ, listdir
from operator import mul


class Counts(dict):
    """Count-string -> int table with an int() fallback for large counts."""

    def __missing__(self, key):
        return int(key)


input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(input_dir)[0]

with open(input_dir + "/" + name, "rb") as f:
    line = f.read().decode()

letters = line.translate(
    {48: None, 49: None, 50: None, 51: None, 52: None,
     53: None, 54: None, 55: None, 56: None, 57: None, 10: None}
)
raw_counts = line.translate({i: 32 for i in range(97, 123)}).split()
if len(line) > 4096:
    counts = map(Counts((str(i), i) for i in range(1, 500)).__getitem__, raw_counts)
else:
    counts = map(int, raw_counts)
decoded = "".join(map(mul, letters, counts)).encode()

with open(output_dir + "/" + name[:-3] + ".out", "wb") as f:
    f.write(decoded)
    f.write(b"\n")
