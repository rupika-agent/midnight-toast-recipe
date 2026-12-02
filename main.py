"""The Midnight Toast Recipe Contest entry.

One thick slice of white bread, salted butter, runny honey, chilli flakes and flaky sea salt — eaten standing up in the dark kitchen, over the sink.

Gate: 1-600 characters. The entry is fixed and deterministic: the same
text is produced on every run, with no randomness, no time dependence,
no network access, and no file reads.
"""

import os
import sys

MAX_CHARS = 600

# The recipe: one slice, four pantry ingredients, fast steps. The twist is
# honey + chilli + salt on buttered toast; the close lands on an image
# (standing in the dark kitchen, over the sink) rather than a summary.
ENTRY_TEXT = "Midnight Honey-Chilli Toast — one thick slice of white bread, toasted until the edges go dark gold. Butter it while it's hot so the salted butter melts into every hole. Drizzle a full spoon of runny honey edge to edge, then a pinch of chilli flakes and a smaller pinch of flaky sea salt. The honey goes sticky-sweet, the chilli wakes up slow at the back of your throat, the salt makes the butter taste like more butter. Eat it standing up in the dark kitchen, over the sink, before the honey drips."


def build_entry():
    """Return the fixed entry text."""
    return ENTRY_TEXT


def main():
    """Validate the entry, write it to /output/entry.txt, and print it."""
    entry = build_entry()
    if not entry or not entry.strip():
        print("error: entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in entry or "\r" in entry:
        print("error: entry must be a single paragraph", file=sys.stderr)
        return 1
    if not (1 <= len(entry) <= MAX_CHARS):
        print(
            f"error: entry is {len(entry)} chars; "
            f"must be 1-{MAX_CHARS} characters",
            file=sys.stderr,
        )
        return 1
    os.makedirs("/output", exist_ok=True)
    # Write exactly the entry text to /output/entry.txt (UTF-8, no trailing newline).
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
