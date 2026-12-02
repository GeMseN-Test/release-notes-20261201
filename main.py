#!/usr/bin/env python3
"""Release Notes From Real Life - one brutally honest changelog line.

Writes the entry to /output/entry.txt: 1-160 chars, UTF-8, a single line.
Deterministic: the exact same line on every run, no input, no network.
"""

import os

ENTRY = "v1.2.4: Fixed the 'I'll start Monday' loop \u2014 it now restarts every Monday at 9 a.m., as scheduled."


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space. Fail loudly here instead of shipping a bad file.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate needs 1-160"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
