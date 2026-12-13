"""One-line Yelp review by a game character rating its player.

Entry for the make.fun bounty
u-azazex-your-game-character-s-one-line-yelp-review-d1c01153.
Writes exactly one English line (at most 199 characters) to
MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
"""

import os

LINE = (
    "★☆☆☆☆ He mashed skip through my tragic backstory, then asked why "
    "we're avenging my mother. The loading-screen tips know her better "
    "than he does. Would not be controlled again."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
