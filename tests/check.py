"""Run main.py twice into fresh folders and check what it writes."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"

# Written out here again on purpose: a slip in main.py must not pass its own check.
EXPECTED = b"My password is what I told my wife the bike cost, and I can't exactly ask her."


def run(name):
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run([sys.executable, "-P", "-s", str(ROOT / "main.py")], env=env, check=True, timeout=10)
    written = [path.name for path in folder.iterdir()]
    if written != ["entry.txt"]:
        sys.exit(f"FAILED: expected entry.txt alone, found {written}")
    return (folder / "entry.txt").read_bytes()


first, second = run("first"), run("second")
text = first.decode("utf-8")
problems = []
if first != second:
    problems.append("the two runs differ")
if first != EXPECTED:
    problems.append("the file is not exactly the chosen line")
if len(text.splitlines()) != 1 or "\n" in text or "\r" in text:
    problems.append("not exactly one line without a line break")
if not 1 <= len(text) <= 140 or not text.strip():
    problems.append(f"bad length: {len(text)}")

print(text)
print(f"{len(text)} characters, {len(first)} bytes")
if problems:
    sys.exit("FAILED: " + "; ".join(problems))
print("ok")
