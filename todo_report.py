#!/usr/bin/env python3
"""Collect TODO/FIXME/HACK comments from a project into a Markdown report."""
import argparse
import os
import re
import sys
from pathlib import Path

PATTERN = re.compile(r"(?:#|//|/\*|<!--|--)\s*(TODO|FIXME|HACK)\b[:\s]*(.*)")
SKIP_DIRS = {".git", "node_modules", "venv", ".venv", "__pycache__", "dist", "build"}
MAX_SIZE = 1_000_000


def scan(root):
    """Return a sorted list of (path, line, tag, text)."""
    root = Path(root)
    found = []
    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            path = Path(folder, name)
            try:
                if not path.is_file() or path.stat().st_size > MAX_SIZE:
                    continue
                text = path.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            for number, line in enumerate(text.splitlines(), 1):
                match = PATTERN.search(line)
                if match:
                    note = re.sub(r"\s*(\*/|-->)\s*$", "", match[2]).strip()
                    found.append((path.relative_to(root).as_posix(), number, match[1], note))
    return sorted(found)


def render(items):
    lines = ["# TODO report", "", f"Total: {len(items)}", ""]
    for path, number, tag, note in items:
        lines.append(f"- **{tag}** `{path}:{number}` {note}".rstrip())
    return "\n".join(lines) + "\n"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", nargs="?", default=".", help="project folder")
    parser.add_argument("-o", "--output", help="write report to a file")
    args = parser.parse_args(argv)
    if not Path(args.path).is_dir():
        parser.error(f"not a folder: {args.path}")
    report = render(scan(args.path))
    if args.output:
        Path(args.output).write_text(report, encoding="utf-8")
    else:
        sys.stdout.buffer.write(report.encode("utf-8"))


if __name__ == "__main__":
    main()
