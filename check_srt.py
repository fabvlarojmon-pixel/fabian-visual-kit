"""Report lines that are too long or subtitle cues that are too short."""

import argparse
import math
from pathlib import Path
import re
import sys


TIME = r"[0-9]{2,}:[0-5][0-9]:[0-5][0-9],[0-9]{3}"
TIMING = re.compile(rf"({TIME})[ \t]+-->[ \t]+({TIME})(?:[ \t]+.*)?")


def milliseconds(timestamp):
    hours, minutes, seconds, fraction = map(int, re.split("[:,]", timestamp))
    return ((hours * 60 + minutes) * 60 + seconds) * 1000 + fraction


def review(source, max_characters, min_seconds):
    if not source.strip():
        raise ValueError("The subtitle file is empty.")

    issues = []
    for block_number, block in enumerate(re.split(r"\n(?:[ \t]*\n)+", source.strip()), 1):
        lines = block.splitlines()
        if len(lines) < 3 or not re.fullmatch(r"[0-9]+", lines[0].strip()):
            raise ValueError(f"Block {block_number} is missing its cue number or text.")

        timing = TIMING.fullmatch(lines[1].strip())
        if not timing:
            raise ValueError(f"Block {block_number} has an invalid timestamp line.")

        start, end = timing.groups()
        duration = (milliseconds(end) - milliseconds(start)) / 1000
        if duration <= 0:
            raise ValueError(f"Block {block_number} must end after it starts.")

        label = f"Cue {lines[0].strip()} ({start} --> {end})"
        if duration < min_seconds:
            issues.append(f"{label}: duration {duration:g} s is below {min_seconds:g} s.")

        for line_number, line in enumerate(lines[2:], 1):
            visible = re.sub(r"</?(?:[biu]|font)(?:\s+[^<>]*)?>", "", line, flags=re.I)
            length = len(visible.strip())
            if length > max_characters:
                issues.append(f"{label}: line {line_number} has {length} characters.")

    return issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 SRT file to review")
    parser.add_argument("--max-characters", type=int, default=42)
    parser.add_argument("--min-seconds", type=float, default=1.0)
    args = parser.parse_args()

    if args.max_characters < 1:
        parser.error("--max-characters must be at least 1")
    if not math.isfinite(args.min_seconds) or args.min_seconds <= 0:
        parser.error("--min-seconds must be a positive finite number")

    try:
        issues = review(
            args.file.read_text(encoding="utf-8-sig"),
            args.max_characters,
            args.min_seconds,
        )
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2

    if issues:
        print("\n".join(issues))
        return 1

    print("No subtitle cues exceeded the review limits.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
