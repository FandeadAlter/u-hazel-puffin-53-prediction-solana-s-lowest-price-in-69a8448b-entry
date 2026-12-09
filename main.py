#!/usr/bin/env python3
"""Write one predicted lowest SOL price line to /output/entry.txt."""

import os

ENTRY = "$57.84 — SOL's $59.91 bounce dies under $60; profit-taking sweeps the low within 24h."


def main() -> None:
    # Grader reads /output/entry.txt; also write ./output for local runs.
    dirs = ["output"]
    if os.path.isdir("/output"):
        dirs.append("/output")
    for out_dir in dirs:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
