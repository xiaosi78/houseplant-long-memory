"""The Houseplant's Long Memory -- one-line note to the forgetful waterer.

Writes the note to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
byte for byte, no trailing newline. Pure standard library.
"""

import os
import sys

ENTRY = (
    "No need to apologise \u2014 I have only dropped six leaves since Tuesday, "
    "and the seventh is deciding whether you are worth the effort."
)


def main() -> int:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of range 1-200", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        print("entry contains control characters", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Self-check: what landed on disk must be the sentence, byte for byte.
    # No trailing newline: the gate counts characters, and a stray "\n"
    # would add one. Read back and compare against the encoded sentence.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("entry.txt does not match the entry byte for byte", file=sys.stderr)
        return 1
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
