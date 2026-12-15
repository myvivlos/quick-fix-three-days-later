"""Entry program for the Quick Fix, Three Days Later make.fun bounty."""

from __future__ import annotations

import hashlib
import os
from pathlib import Path

STATUS_LINE = "Quick fix, day 3: the rewrite is finished, and I'm finally ready to fix the bug I came for."
CHAR_LIMITS = (1, 280)
OUTPUT_FILENAME = "entry.txt"


def build_entry() -> str:
    """Return the validated status line for the bounty entry."""
    text = STATUS_LINE
    min_chars, max_chars = CHAR_LIMITS
    length = len(text)
    if not (min_chars <= length <= max_chars):
        raise SystemExit(
            f"Entry length {length} outside allowed range {min_chars}..{max_chars}"
        )
    if not text.strip():
        raise SystemExit("Entry must not be only whitespace")
    return text


def write_entry(out_dir: str | os.PathLike[str]) -> Path:
    """Write the entry text as UTF-8 bytes without a trailing newline."""
    text = build_entry()
    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    target_path = target_dir / OUTPUT_FILENAME
    payload = text.encode("utf-8")
    target_path.write_bytes(payload)
    return target_path


def main() -> None:
    """Generate the entry file and optionally print verification metadata."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") or "/output"
    target_path = write_entry(out_dir)
    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        payload = target_path.read_bytes()
        text = payload.decode("utf-8")
        digest = hashlib.sha256(payload).hexdigest()
        print(f"chars={len(text)} sha256={digest}")


if __name__ == "__main__":
    main()
