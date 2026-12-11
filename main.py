# -*- coding: utf-8 -*-
"""make.fun entry program (bounty 4).

Bounty: The Robots Moved In: One-Line Joke Contest
(make.fun slug: u-adzinsyariif-the-robots-moved-in-one-line-joke-96448ea7)

Writes the exact draft one-line entry to /output/entry.txt.
The entry text is a DRAFT presented for the owner's approval; it is NOT
yet owner-approved. Do NOT submit until the owner approves the exact text.
Verified at 148 characters. No trailing newline is added, so the file is
byte-identical to the draft line.

Character-limit rule: no character limit was stated on the bounty page, so
this program applies the 199-character ceiling used by the other one-line
bounties' gates as a safety bound (see SESSION.md). The program asserts
one line of 1-199 characters before writing.
"""
import os

# The draft entry line, verbatim. Never edit this string without the
# owner's approval: it is the exact text that will be judged.
ENTRY = "The robots moved in quietly: now the vacuum judges my crumbs, the fridge orders kale, and the toaster has scheduled a meeting about my life choices."
MAX_CHARS = 199  # safety bound: no limit stated on the bounty page; matches the other one-line bounties' gate

def main():
    assert "\n" not in ENTRY, "entry must be exactly one line"
    assert 1 <= len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is 1-{MAX_CHARS}"
    os.makedirs("/output", exist_ok=True)
    # newline="" keeps the write byte-exact: no platform newline translation,
    # and no trailing newline is appended, so the file holds exactly ENTRY.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
