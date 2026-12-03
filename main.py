"""One Emoji for Your Wallet Today.

Writes exactly one emoji -- the wallet's mood today -- to /output/entry.txt.
No words, no letters, no numbers: one grapheme, no trailing newline.

The emoji is the melting face: the wallet is nearly empty, the gas money
melted away, and the grind goes on anyway. Broke, overheated, still here.
"""

import os
import sys
import unicodedata

# U+1FAE0 MELTING FACE -- broke but still going.
EMOJI = "\U0001fae0"

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate only ever sees one emoji: refuse to write anything else.
    if len(EMOJI) != 1 or EMOJI.isspace() or unicodedata.category(EMOJI) == "Cn":
        sys.exit("refusing to write: EMOJI must be exactly one assigned character")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)


if __name__ == "__main__":
    main()
