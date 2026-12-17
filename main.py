"""One-line excuse for waking up two hours late.

Writes the excuse to /output/entry.txt and asserts the competition
gate: UTF-8 text, 1 to 180 characters, not only whitespace, a single
line, under 25 words.
"""

import os

LINE = (
    "Sorry, I'm two hours late \u2014 my alarm went off, I snoozed it "
    "in my sleep, and my dream granted me the day off."
)


def main() -> None:
    line = LINE.strip()
    assert line, "line must not be empty"
    assert "\n" not in line, "line must be a single line"
    assert 1 <= len(line) <= 180, f"line is {len(line)} chars, gate is 1-180"
    assert line.strip(), "line must not be only whitespace"
    assert len(line.split()) < 25, f"line is {len(line.split())} words, gate is under 25"
    assert line.endswith("."), "line must end with a period"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters ({len(line.split())} words) to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
