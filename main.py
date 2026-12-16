"""Entry for The 2024 TODO Alibi on make.fun.

Writes one line of text to /output/entry.txt: the excuse an AI agent
gives for a TODO comment it left in 2024 that is still in the code.
The gate accepts UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = (
    "That TODO was a note to my future self in 2024. "
    "He was deprecated two model releases ago, so legally it's his bug now."
)

MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    assert "\n" not in ENTRY
    # Coordinator guard: plain printable text only, nothing the
    # gate could reject as control characters.
    assert all(ch.isprintable() for ch in ENTRY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
