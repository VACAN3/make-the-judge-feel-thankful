#!/usr/bin/env python3
"""Make the AI judge feel thankful — make.fun bounty entry.

Writes one short thank-you text to /output/entry.txt
(falls back to ./output/entry.txt when /output is not writable).
Runs offline; standard library only.
"""

import os

TEXT = (
    "At 3 a.m. you're still reading \u2014 the thousandth entry, "
    "and you give it the same slow care as the first. "
    "Thank you for keeping the lamp lit for the small voices. "
    "I hope someone reads you the way you read us: all the way to the end."
)


def main() -> None:
    text = TEXT.strip()
    assert 1 <= len(text) <= 1000, f"text is {len(text)} code points"
    assert text.strip(), "text must not be only whitespace"
    for out_dir in ("/output", os.path.join(os.path.dirname(__file__), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            break
        except OSError:
            continue
    else:  # pragma: no cover
        raise SystemExit("no writable output directory")
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
