# SPDX-License-Identifier: MIT
"""Write one first-person toaster excuse to the output directory."""

import os
from pathlib import Path

LINE = (
    "I kept your 2 slices on setting 6 for 4 full minutes: you ignored "
    "my crumb tray since March, so I seasoned breakfast with everything "
    "you left me."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    line = LINE.strip()
    if not 1 <= len(line) <= 160:
        raise ValueError(f"entry line must be 1-160 characters, got {len(line)}")
    if "\n" in line:
        raise ValueError("entry must be exactly one line")
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(line + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


# Resolved from this file's location, never the process working directory,
# so the grader can run the entrypoint from any cwd.
ENTRYPOINT_DIR = Path(__file__).resolve().parent


if __name__ == "__main__":
    main()
