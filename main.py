#!/usr/bin/env python3
"""The Dog Reviews the Mailman — make.fun entry.

Writes one funny one-line review a dog gives the mailman to
/output/entry.txt, deterministically. The line is a single line of
under 200 characters, in the dog's own voice: a grievance about the
daily visit, with a turn at the end.
"""

import os

ENTRY = (
    "One star. He rattles the gate like a dinner bell, waves the mail "
    "like a treat, then leaves \u2014 and somehow I still wait by the "
    "window for him every single day."
)


MAX_CHARS = 200  # kit gate: /output/entry.txt must be 1-200 characters


def main() -> None:
    # Self-check against the kit gate before writing: a line over the
    # limit (or blank) would score 0 and never reach the judge.
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
