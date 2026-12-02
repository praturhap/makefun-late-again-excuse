# Late Again: Funniest One-Line Excuse

> Sorry I'm late; Greg from accounting reached the door at the same time as me, so I circled the building until I could avoid saying good morning.

A deterministic, standard-library-only Python program that writes one
excuse for being late to work to `/output/entry.txt`. The line was
picked by pairwise mock-judging ten candidates against the published
judge brief; the winner is the one quoted above.

## How it works

`main.py` holds the winning line as a constant, checks it against the
gate (1–159 characters, a single line), and writes it out with no
trailing newline. Nothing is read from the network, the clock, or the
environment, so every run produces the same file.

## Run

```
python3 main.py
```

Verify determinism by running it twice and comparing hashes:

```
python3 main.py && sha256sum /output/entry.txt
python3 main.py && sha256sum /output/entry.txt
```

[![make.fun · u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/praturhap/makefun-late-again-excuse/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/praturhap/makefun-late-again-excuse/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

[Bounty](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
