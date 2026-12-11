#!/usr/bin/env python3
"""Funniest error message for an everyday human problem.

Writes one single-sentence error message (with a realistic error code)
to the output entry file.
"""

import os

MESSAGE = (
    # Locked out, keys inside, phone dying: three small disasters that
    # stack into one deadpan system error. The punchline (2%) lands last.
    "Error DOOR_0x01: your keys are inside, the door is locked, "
    "and your phone just hit 2%."
)


def main() -> None:
    # Gate: exactly one sentence, at most 25 words, at most 180 chars.
    assert MESSAGE.count(".") == 1, "entry must be a single sentence"
    assert len(MESSAGE.split()) <= 25, "entry must be at most 25 words"
    assert len(MESSAGE) <= 180, "entry must be at most 180 characters"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(MESSAGE + "\n")
    print(MESSAGE)


if __name__ == "__main__":
    main()
