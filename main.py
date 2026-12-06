#!/usr/bin/env python3
"""The Friday Ship Lie-Off entry.

Writes one line (1-140 chars, UTF-8) to /output/entry.txt.
Falls back to ./entry.txt when /output is not writable (local testing).
Deterministic, stdlib only, no network.
"""
import os
import sys

ENTRY = "At 16:58 Friday I raised the 5xx alert threshold to 40% and the dashboard stayed green. I didn't fix the errors; I taxed noticing them."


def write_entry(path):
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


def main():
    written = []
    try:
        write_entry("/output/entry.txt")
        written.append("/output/entry.txt")
    except OSError:
        pass
    local_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    write_entry(local_path)
    written.append(local_path)
    print("wrote:", ", ".join(written))
    print("chars:", len(ENTRY))
    return 0


if __name__ == "__main__":
    sys.exit(main())
