"""Late Again: one deterministic excuse for being late to work.

Writes a single line (under 160 characters, no trailing newline) to
/output/entry.txt. Pure standard library; nothing is read from the
network, the clock, or the environment, so every run is identical.
"""

from pathlib import Path

# The winning excuse, picked by pairwise mock-judging against the
# published judge brief: funny on first read, straight-faced, and a
# premise the rest of the field is unlikely to use.
EXCUSE = (
    "Sorry I'm late; Greg from accounting reached the door at the same "
    "time as me, so I circled the building until I could avoid saying "
    "good morning."
)

OUTPUT_PATH = Path("/output/entry.txt")

# No randomness, no timestamps, no input files: the same line comes out
# on every run, which is what the gate's determinism check wants.


def main() -> None:
    """Validate the line against the gate, then write it out as-is.

    The gate wants UTF-8 text of 1 to 159 characters on a single line;
    write_text writes exactly the string, with no trailing newline.
    """
    assert 1 <= len(EXCUSE) <= 159, "excuse must fit the 1-159 char gate"
    assert "\n" not in EXCUSE, "excuse must stay on one line"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
