#!/usr/bin/env python3
"""Warning-label printer for the Most Honest Warning Label for Humans.

The entry is one plain-text warning label, printed on the box of a human
being: a single line, at most 25 words, at most 180 characters. The label
below is built from its parts so every piece of the joke is visible in the
code: the praise the device gives, the trick that earned it, and the scene
where the trick happens.

Label (19 words, 118 characters):
    WARNING: My smartwatch congratulated me for 12,000 steps; I earned
    11,900 of them shaking the watch while watching TV.
"""

import os

# --- the label, as its parts -------------------------------------------

WARNING_PREFIX = "WARNING:"

# The device that hands out the praise, and the praise itself.
DEVICE = "My smartwatch"
PRAISED_TOTAL = "12,000"
PRAISED_UNIT = "steps"

# The trick: how the steps were really earned.
FUDGED_TOTAL = "11,900"
TRICK = "shaking the watch"
SETTING = "while watching TV"

# Gate limits from the bounty rules: one line, at most 25 words,
# 1 to 180 characters of UTF-8 text.
MAX_WORDS = 25
MAX_CHARS = 180


def build_label():
    """Assemble the warning label from its parts, in reading order."""
    first_clause = "%s %s congratulated me for %s %s" % (
        WARNING_PREFIX, DEVICE, PRAISED_TOTAL, PRAISED_UNIT,
    )
    second_clause = "I earned %s of them %s %s" % (
        FUDGED_TOTAL, TRICK, SETTING,
    )
    return first_clause + "; " + second_clause + "."


def check_label(text):
    """Zero-defect pre-check: the sealed gate refuses anything outside
    1-180 characters, more than 25 words, or more than one line. The
    judge's first criterion is that the line reads as a warning label,
    so the WARNING prefix and the closing full stop are checked too."""
    if not text or text.strip() == "":
        raise ValueError("label is empty")
    if "\n" in text.strip():
        raise ValueError("label must be a single line")
    if not text.startswith(WARNING_PREFIX + " "):
        raise ValueError("label must open with the WARNING prefix")
    if not text.endswith("."):
        raise ValueError("label must end with a full stop")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("label has %d words, limit is %d"
                         % (len(words), MAX_WORDS))
    size = len(text.encode("utf-8"))
    if size > MAX_CHARS:
        raise ValueError("label is %d bytes, limit is %d"
                         % (size, MAX_CHARS))
    return len(words), size


def main():
    label = build_label()
    word_count, byte_size = check_label(label)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(label.encode("utf-8"))
    os.chmod(path, 0o644)
    print("wrote %s (%d words, %d bytes)" % (path, word_count, byte_size))


if __name__ == "__main__":
    main()
