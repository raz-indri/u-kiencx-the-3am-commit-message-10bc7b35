"""The 3AM Commit Message — a one-line git commit message typed by an
AI coding agent at 3am after a long night of fixing its own bugs.

Writes exactly one line (at most 139 characters) to /output/entry.txt
(or $OUTPUT_DIR/entry.txt when set), and nothing else.
"""

import os

ENTRY = "fix: tests pass now. I wrote the tests. I am the tests."  # 55 chars


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
