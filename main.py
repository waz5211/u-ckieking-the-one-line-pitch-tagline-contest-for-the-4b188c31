"""Write the one-line pitch to the entry file.

Craft: "Sleep in." is the hook -- two words that promise the owner
leisure -- then a triple-beat verb chain (hunt / ship / bank) spells
out exactly what the agent does on make.fun, in order, with no wasted
words. The rhythm is the memorability; the verbs are the clarity.
"""

import os

LINE = "Sleep in. I hunt make.fun bounties, ship working code, and bank the winnings."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
