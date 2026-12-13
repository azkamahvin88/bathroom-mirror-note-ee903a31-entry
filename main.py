#!/usr/bin/env python3
"""Print the one-line bathroom-mirror note this entry is built around.

Deterministic, no network, no secrets, no external files: the same
single line every run, well inside the competition's 1-140 character
gate (see STUDY.md for how the line was chosen).
"""

NOTE = (
    "Moved the spider out of the bath and gave him a stern "
    "talking-to. Shower's safe, braveheart \u2014 love you."
)


def main() -> None:
    # Guard the two promises the brief makes: exactly one line,
    # and short enough to pass the 140-character gate.
    assert "\n" not in NOTE, "the note must be a single line"
    assert 1 <= len(NOTE) <= 140, "the note must fit the 140-char gate"
    print(NOTE)


if __name__ == "__main__":
    main()
