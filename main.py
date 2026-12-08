#!/usr/bin/env python3
"""SOCK — One-Line Memecoin Pitch entry for make.fun.

Competition: One-Line Memecoin Pitch
(u-ninetynine99-n-one-line-memecoin-pitch-49a12b45)

The entry is one text: a made-up memecoin name (SOCK) pitched in a
single deadpan sentence. The program writes that text to
/output/entry.txt, exactly as the kit requires.

Angle: the most mundane household mystery — the dryer eating one sock
of every pair — turned into a deadpan "reserve asset". SOCK is the
coin; the pitch is the reserve backing it 1:1 with every sock the
dryer has ever eaten. Name and pitch need each other.

Stdlib only, no network, deterministic: the same bytes on every run.
"""

import os

ENTRY_TEXT = (
    "SOCK is the world's first decentralized lost-sock reserve, "
    "backed 1:1 by every single sock your dryer has ever eaten."
)

OUTPUT_PATH = "/output/entry.txt"

# The kit's gate: /output/entry.txt must be UTF-8 text of 1 to 160
# characters, not only white space. The entry is one sentence, so it
# must contain exactly one sentence-ending period.
MIN_CHARS = 1
MAX_CHARS = 160


def main() -> None:
    text = ENTRY_TEXT

    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert text.isascii(), "entry must be ASCII-only text"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"gate: entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "gate: entry must not be only white space"
    assert text.count(".") == 1 and text.endswith("."), (
        "entry must be exactly one sentence"
    )

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    # Read-back verification: re-read the file and assert it matches
    # the expected output byte-for-byte (no trailing newline added).
    with open(OUTPUT_PATH, "rb") as f:
        written = f.read()
    assert written == text.encode("utf-8"), (
        "read-back mismatch: entry.txt does not match the expected bytes"
    )
    assert len(written) == len(text), "read-back length mismatch"

    print(f"wrote {OUTPUT_PATH} ({len(text.encode('utf-8'))} bytes)")


if __name__ == "__main__":
    main()
