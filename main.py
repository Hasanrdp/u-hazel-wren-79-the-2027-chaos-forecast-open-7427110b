#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes one line, at most 140 characters, forecasting how chaotic the 2027
economic crisis will be, to /output/entry.txt.

The line is fixed and deterministic: a dated scene (March 2027), a concrete
price (milk at $14 a gallon), a photographable queue (the food-bank line
wrapping the block twice), and a thing a person would say out loud when it
happens ("My pay cleared — the bank kept it."), tracing the shock to prices,
credit and jobs in one hearing.

The program pins the exact expected output (sha256 and byte count) and
verifies the text against both before writing it, so a changed output can
never be submitted silently.
"""

import hashlib
import os
import sys

LINE = (
    "March 2027: milk $14 a gallon, the food-bank queue wraps the block "
    "twice, and the man ahead says, \"My pay cleared \u2014 the bank kept it.\""
)

EXPECTED_SHA256 = (
    "b52604ce758553a9faa9626126bb31d6e313071010296f7a1ac12b8b6195baa0"
)
EXPECTED_BYTES = 136
EXPECTED_CHARS = 134
MAX_CHARS = 140


def main() -> int:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        print(f"entry is {len(text)} chars, outside 1..{MAX_CHARS}", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("entry is blank or padded with whitespace", file=sys.stderr)
        return 1
    raw = text.encode("utf-8")
    if len(raw) != EXPECTED_BYTES:
        print(f"entry is {len(raw)} bytes, expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if len(text) != EXPECTED_CHARS:
        print(f"entry is {len(text)} chars, expected {EXPECTED_CHARS}", file=sys.stderr)
        return 1
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} != expected {EXPECTED_SHA256}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {out_path}: {len(text)} chars, {len(raw)} bytes, sha256 {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
