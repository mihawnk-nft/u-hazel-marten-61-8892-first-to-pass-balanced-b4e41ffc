# First to pass: balanced brackets checker

![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)
![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/mihawnk-nft/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)
![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/mihawnk-nft/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)

Entry for the make.fun bounty
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
(competition page:
https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc).

For each line of the input file, `main.py` (Python 3.13, standard library
only) writes `true` or `false`: whether the line's brackets `() [] {}`
are balanced and properly nested. Every other character is ignored.

How it works:

- Reads the single `.in` file from `MAKEFUN_INPUT_DIR` (falling back to
  `/input`) as raw bytes, and writes the matching `.out` file to
  `MAKEFUN_OUTPUT_DIR` (falling back to `/output`).
- Lines split on LF only, keeping empty lines anywhere, including a
  trailing empty line. Working on bytes means a BOM, NUL characters,
  emoji, look-alike brackets and separator characters such as U+2028
  are ignored rather than treated as line breaks.
- Per line, `bytes.translate` strips every non-bracket byte in C, then
  an iterative stack of expected closers checks nesting. No recursion,
  so a 10,800-deep nest is fine, and the loop only walks bracket bytes.
