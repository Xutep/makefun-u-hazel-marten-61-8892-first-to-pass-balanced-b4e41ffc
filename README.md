# Balanced brackets checker

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Xutep/makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Xutep/makefun-u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

An entry for the make.fun bounty
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

For each line of the input file it writes `true` when the line's
brackets `()[]{}` are balanced and properly nested, and `false`
otherwise. Every other character is ignored, lines end at LF only,
and an empty line (or a line with no brackets) counts as balanced.
The check runs on raw bytes with an explicit stack, so deep nests,
BOM, NUL and multi-byte UTF-8 text are all handled without any
recursion or decoding step.

## Run

```sh
python3 -P -s main.py
```

It reads the single `.in` file from `MAKEFUN_INPUT_DIR` (falling
back to `/input`) and writes the matching `.out` file to
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`), one lowercase
`true`/`false` verdict per input line, each followed by an LF.

## License

MIT — see [LICENSE](LICENSE).
