"""The honest restart popup, in one line.

Writes the entry line to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output when the variable is not set).
"""

import os

LINE = (
    "Restart required, and yes, we know it's 4:59 on Friday, you're "
    "half-deployed to production, and the one person who can roll it "
    "back left at 4:30. We've been politely holding this since Tuesday."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
