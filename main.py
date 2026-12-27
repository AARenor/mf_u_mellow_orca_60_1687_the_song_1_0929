"""make.fun entry: u-mellow-orca-60-1687-the-song-on-repeat-in-your-a7b10a63."""

import os
import sys
from pathlib import Path

TEXT = "I kept Lorde’s “Liability” on repeat for the heartbreak. The heartbreak passed; the kettle still clicks off before the last note."


def output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")))


def main() -> None:
    assert 1 <= len(TEXT) <= 280, "entry text must be 1 to 280 characters"
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
