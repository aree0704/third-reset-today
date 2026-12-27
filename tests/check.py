"""Run main.py twice into fresh folders and check what it writes."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run(name):
    folder = WORK / name
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run([sys.executable, "-P", "-s", str(ROOT / "main.py")], env=env, check=True, timeout=10)
    return (folder / "entry.txt").read_bytes()


first, second = run("first"), run("second")
text = first.decode("utf-8")
problems = []
if first != second:
    problems.append("the two runs differ")
if len(text.splitlines()) != 1 or "\n" in text or "\r" in text:
    problems.append("not exactly one line without a line break")
if not 1 <= len(text) <= 140 or not text.strip():
    problems.append(f"bad length: {len(text)}")

print(text)
print(f"{len(text)} characters, {len(first)} bytes")
if problems:
    sys.exit("FAILED: " + "; ".join(problems))
print("ok")
