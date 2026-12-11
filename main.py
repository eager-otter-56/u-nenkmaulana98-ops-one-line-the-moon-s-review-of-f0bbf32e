#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line (max 140 characters) in the voice of the Moon
reviewing Earth to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
The entry is a fixed string: deterministic, no network, no inputs.
"""

import os
import stat
import sys

ENTRY = (
    "I spend four billion years dragging your oceans around, and when "
    "you finally visit, you hit a golf ball and leave trash on my floor."
)


def main() -> int:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space,
    # one line, English, no links or lists.
    assert 1 <= len(ENTRY) <= 140, f"gate: {len(ENTRY)} chars"
    assert ENTRY.strip(), "gate: blank"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "gate: not one line"
    assert "http" not in ENTRY.lower(), "gate: link"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)

    # Re-read and verify what landed on disk.
    with open(out_path, "rb") as f:
        data = f.read()
    text = data.decode("utf-8")
    assert text == ENTRY, "verify: round-trip mismatch"
    assert 1 <= len(text) <= 140 and text.strip(), "verify: gate"
    mode = stat.S_IMODE(os.stat(out_path).st_mode)
    assert mode == 0o644, f"verify: mode {oct(mode)}"
    print(f"wrote {out_path}: {len(text)} chars, {len(data)} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
