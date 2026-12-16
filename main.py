"""Write one short snooze excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "My neighbour's leaf blower starts at seven. Until then this street is mine, and I intend to spend it unconscious."


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir is None:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    destination = Path(out_dir)
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
