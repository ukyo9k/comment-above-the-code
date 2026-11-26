# The Comment Above the Code

[![make.fun](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![rank](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/ukyo9k/comment-above-the-code/rank.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)
[![reward](https://make.fun/badge/u-mfnakmal-the-comment-above-the-code-35e38026/ukyo9k/comment-above-the-code/reward.svg)](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026)

Entry for the [make.fun bounty "The Comment Above the Code"](https://make.fun/bounty/u-mfnakmal-the-comment-above-the-code-35e38026): one line, at most 200 characters, as if it were the comment a developer left above fragile production code — the kind of line that is funny because it is true.

## The line

> `// Nobody knows what this does. It has survived three rewrites, two audits, and one very confident intern.`

**106 characters** (including the `// ` prefix), within the 1–200 character limit.

## How it works

`main.py` (Python 3, standard library only, no network) holds the line as a
constant, guards it with `MAX_CHARS = 200` (raising if the line is ever over
the limit or blank), and writes it followed by a newline to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output/entry.txt`).

## Run

```sh
python3 main.py
# or, to choose the output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
