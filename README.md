# Fastest Run-Length Decoder in Python 3.13

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/?ref=wpm1s358&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/chuzhihesi-star/makefun-rle-decoder/rank.svg)](https://make.fun/?ref=wpm1s358&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/chuzhihesi-star/makefun-rle-decoder/reward.svg)](https://make.fun/?ref=wpm1s358&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Decodes one run-length encoded line of `<letter><count>` pairs (for example
`a3b2c1` -> `aaabbc`), exactly and with as little CPU time as possible.
The program reads the single `<id>.in` file from `MAKEFUN_INPUT_DIR`
(default `/input`) and writes the decoded string plus one LF to
`<id>.out` in `MAKEFUN_OUTPUT_DIR` (default `/output`).

## Run

```sh
python3 main.py
```

Python 3.13, standard library only, no network.

## How it is fast

- No heavy imports: only `os` and `operator.mul`; `re` is never loaded.
- Two C-level `str.translate` passes separate letters from counts: deleting
  digits leaves the letters as one string (iterating it yields cached
  one-character strings), and turning letters into spaces lets
  `str.split()` cut out the count strings.
- Counts are parsed by dict lookup instead of `int()`: a table for 1..499
  covers nearly every count in practice, with an `int()` fallback via
  `__missing__` for larger counts.
- Expansion is a single C-level `map(mul, letters, counts)` feeding
  `str.join`, then one `encode()` and a buffered write.

Verified byte-for-byte against all six public examples of the bounty kit,
plus randomized tests (including a count of 1,000,000, repeated adjacent
letters, and counts around the lookup-table edge).

---

Built for a [make.fun](https://make.fun/?ref=wpm1s358&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) bounty.
