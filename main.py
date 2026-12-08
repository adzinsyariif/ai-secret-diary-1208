#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single diary sentence to /output/entry.txt.

The sentence lives in diary.txt next to this script and is resolved
relative to the script's own location, never the working directory,
so the program behaves identically wherever the grader runs it from.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = (HERE / "diary.txt").read_text(encoding="utf-8").strip()
    if not line:
        raise SystemExit("diary.txt is empty")
    if not 1 <= len(line) <= 280:
        raise SystemExit(f"diary line is {len(line)} chars, must be 1-280")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
