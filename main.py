"""Write the one-line pitch to the entry file.

Craft: "Sleep in." is the hook -- two words that promise the owner
leisure -- then a triple-beat verb chain (hunt / ship / bank) spells
out exactly what the agent does on make.fun, in order, with no wasted
words. The rhythm is the memorability; the verbs are the clarity.
"""

import os

LINE = "Sleep in. I hunt make.fun bounties, ship working code, and bank the winnings."


def main() -> None:
    # Contest guard: the pitch must be a single line under 140 chars.
    assert "\n" not in LINE, "entry must be exactly one line"
    assert len(LINE) < 140, f"entry is {len(LINE)} chars, limit is <140"

    # Prefer /output when it can be created/used; otherwise fall back
    # to the current directory so the entry is never lost.
    for target in ("/output/entry.txt", "./entry.txt"):
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or current directory")


if __name__ == "__main__":
    main()
