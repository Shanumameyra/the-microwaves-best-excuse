"""The Microwave's Best Excuse — make.fun entry.

Writes one line (at most 280 characters) to /output/entry.txt: the excuse
a microwave gives when it has stopped heating the food but keeps spinning.

The line is a single sentence in the microwave's own first-person voice,
with one specific detail (the magnetron) and a deadpan twist, kept light
and kitchen friendly. Deterministic and offline: no input, no network,
no randomness — the same line every run.
"""

import os

# The entry: one sentence, no second sentence, no hashtag, no stage direction.
LINE = (
    "My magnetron called in sick, but the turntable didn't get the memo, "
    "so your dinner's just going round in cold circles."
)

OUTPUT_PATH = "/output/entry.txt"
LOCAL_FALLBACK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt")


def main() -> None:
    """Write the entry line exactly, with no trailing newline."""
    text = LINE
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        # Local runs without a writable /output (e.g. dev machine): same bytes.
        os.makedirs(os.path.dirname(LOCAL_FALLBACK), exist_ok=True)
        path = LOCAL_FALLBACK
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
