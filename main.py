"""Write the fixed late excuse to the make.fun output directory."""

import os
from pathlib import Path


MIN_LEN = 1
MAX_LEN = 199
TEXT = "Sorry I'm late — my umbrella sued my raincoat for defamation, and I got subpoenaed as a character witness on my own doorstep."


def main():
    # The bounty caps the entry at 199 characters.
    assert MIN_LEN <= len(TEXT) <= MAX_LEN
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
