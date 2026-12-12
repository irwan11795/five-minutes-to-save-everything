#!/usr/bin/env python3
"""Five Minutes to Save Everything.

Writes one honest restart-popup line to entry.txt in the grader output
directory. Standard library only.
"""

import os
import sys
import tempfile

# One punch only: the countdown and the single Save button come first,
# then the loss no restore can undo -- the perfect sentence not yet typed.
ENTRY = (
    "Restart in 4:59: [Save] everything except the perfect sentence "
    "you haven't typed yet."
)


def validate(text):
    """One plain-text line, 1-199 characters, no surrounding whitespace."""
    if not isinstance(text, str):
        return False
    if not 1 <= len(text) <= 199:
        return False
    if text != text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return bool(text.strip())


def output_dir():
    """MAKEFUN_OUTPUT_DIR, then /output, then ./output, then a temp dir."""
    candidates = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        candidates.append(env_dir)
    candidates.append("/output")
    candidates.append(os.path.join(os.getcwd(), "output"))
    for path in candidates:
        try:
            os.makedirs(path, exist_ok=True)
            if os.path.isdir(path) and os.access(path, os.W_OK):
                return path
        except OSError:
            continue
    return tempfile.mkdtemp(prefix="restart-required-")


def main():
    if not validate(ENTRY):
        print("entry failed validation", file=sys.stderr)
        return 1
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
