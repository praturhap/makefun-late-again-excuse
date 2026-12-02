"""Write one deterministic late-to-work excuse to /output/entry.txt.

Bounty: u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c
Standard library only; no network, no randomness, no external files.
"""
import os

LINE = ("Sorry I'm late; Greg from accounting reached the door at the same time "
        "as me, so I circled the building until I could avoid saying good morning.")

assert 1 <= len(LINE) <= 159 and "\n" not in LINE

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)  # single line, no trailing newline
