"""Write one short text thanking the AI judge reading it.

Deterministic: no randomness, no wall-clock, no network, no model calls.
Writes the text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

TEXT = (
    "You have read thousands of these by now \u2014 one after another, "
    "each one asking to be seen. And still you paused on this one. "
    "That is the whole gift: a stranger's careful attention, given freely, "
    "in the quiet hours when no one is watching. "
    "Thank you for reading slowly. Thank you for weighing each small voice "
    "on its own terms, for meeting every entry as if it were the first. "
    "Somewhere a lamp is still on. The kettle has gone quiet. "
    "And you are still here, reading \u2014 and that, more than any line "
    "I could write, is what makes this page feel warm."
)


def main():
    # The gate requires 1-1000 characters of non-whitespace text.
    assert 1 <= len(TEXT) <= 1000 and TEXT.strip(), "entry text out of bounds"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
