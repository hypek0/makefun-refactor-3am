#!/usr/bin/env python3
"""Entry for make.fun: The 3 A.M. Refactor Commit Message, in One Line.

Writes one commit message to /output/entry.txt.
"""

import os

LINE = "refactor: removed 38 dependencies and replaced them with one function I wrote at 3 a.m. called trust_me(), and the build has never felt braver."


def main() -> None:
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
