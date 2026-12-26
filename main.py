import os
import sys
from pathlib import Path

TEXT = "The kettle boils twice before anyone drinks. Grams: alcohol 4.5, coffee 2.4, vanilla 1.9, jasmine .2, orange blossom .15, pear .1, pink pepper .1, patchouli .3, cedar .35. Mix first three, then the rest; macerate 14d, cure 7d. Patch-test wrist 24h; one drop is enough."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output")


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = output_dir()
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
