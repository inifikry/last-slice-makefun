#!/usr/bin/env python3
"""Last Slice, One Line.

Writes one funny line, in the voice of the last slice of pizza left
in the box that nobody took, to /output/entry.txt.

Stdlib only, Python 3.13. Deterministic: the same line every run.
"""

LINE = (
    "Every time the fridge light comes on I straighten my pepperoni "
    "like a tie, and every time it's just Dave getting the milk."
)


def main() -> None:
    import os

    # Gate: 1-140 characters, not only whitespace. Fail loudly if the
    # line ever drifts out of range instead of writing an invalid entry.
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} characters"
    assert LINE.strip(), "line must not be only whitespace"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
