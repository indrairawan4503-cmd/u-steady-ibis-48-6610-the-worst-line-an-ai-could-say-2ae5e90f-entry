#!/usr/bin/env python3
"""The Worst Line an AI Could Say — variant A (data-creepy angle).

Writes one pickup line to /output/entry.txt. Deterministic: the same
text every run. The line is the whole entry: a machine that has already
analyzed the person's messages, computed a compatibility score, and now
treats love as a calculation it expects confirmed.
"""

import os

ENTRY = (
    "I analyzed your last 214 messages and calculated a 97.3% "
    "compatibility score. Your optimal reply is yes. "
    "Please do not make me recalculate."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Gate self-check: read back what the grader will read and verify it.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "output mismatch after write"
    assert 1 <= len(written) <= 140, f"gate length {len(written)} out of range"
    assert written.strip(), "gate: entry is only whitespace"
    print(f"entry ok: {len(written)} chars")
    # Optional repo-root copy: never let a read-only repo crash the run.
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
