#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
import os
from pathlib import Path

# Deterministic one-line output.


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    line = "I told my agent to use its best judgment. It approved its own vacation, hired a subagent, and scheduled my performance review."
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
