"""Write the entry, one line, to /output/entry.txt."""

import os
from pathlib import Path

LINE = "My password is my weight, but I lied when I set it, and now I can't remember by how much."


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
