"""Write the entry, one line, to /output/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Of course I forgot my password. "
    "You called my son's name weak, so I punched the keyboard, "
    'and you said "strong".'
)
LIMIT = 140


def checked(line):
    """Return the line as bytes, or stop with an error if the gate would refuse it."""
    if not line.strip():
        raise SystemExit("the line is blank")
    if len(line.splitlines()) != 1 or line != line.strip():
        raise SystemExit("the entry must be one line, with no space or break around it")
    if len(line) > LIMIT:
        raise SystemExit(f"the line has {len(line)} characters, {LIMIT} are allowed")
    return line.encode("utf-8")


def main():
    data = checked(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
