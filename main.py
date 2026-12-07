"""The Bank Kept It — a one-line 2027 chaos forecast.

The entry imagines March 2027 through a single street scene: milk at
fourteen dollars a gallon, a food-bank line that bends around the block
twice, and the man at the front of it saying his pay went in but the
bank held on to it. The shock is traced back to prices, credit and
jobs — the three things that break at once when a system tips over.

This program does one small, checkable job: it makes sure the forecast
line is exactly the line it claims to be, then writes it out. It uses
only the standard library, reads nothing from the clock or the network,
and makes no random choices, so every run produces the same bytes.
"""

import hashlib
import os
import sys

# The forecast line itself. One sentence, no trailing newline in the
# output — the bytes written are exactly this string encoded as UTF-8.
FORECAST = (
    'March 2027: milk $14 a gallon, the food-bank queue wraps '
    'the block twice, and the man ahead says, "My pay cleared '
    '\u2014 the bank kept it."'
)

# The fingerprint the line must match before anything is written.
# These numbers come from the competition brief and are the ground
# truth for this entry: if a check below disagrees, the program
# stops instead of writing a wrong file.
EXPECTED_DIGEST = (
    "b52604ce758553a9faa9626126bb31d6e313071010296f7a1ac12b8b6195baa0"
)
EXPECTED_BYTES = 136
EXPECTED_CHARS = 134
MAX_CHARS = 140


def encoded_line():
    """Return the forecast as UTF-8 bytes."""
    return FORECAST.encode("utf-8")


def check_line(payload):
    """Refuse to continue unless the line matches every pin.

    Raises SystemExit with a message when any check fails, so a
    mistyped line can never reach the output file.
    """
    if not 1 <= len(FORECAST) <= MAX_CHARS:
        sys.exit("forecast outside the 1..140 character gate")
    if len(FORECAST) != EXPECTED_CHARS:
        sys.exit("forecast is not 134 characters")
    if len(payload) != EXPECTED_BYTES:
        sys.exit("forecast is not 136 bytes")
    digest = hashlib.sha256(payload).hexdigest()
    if digest != EXPECTED_DIGEST:
        sys.exit("forecast SHA-256 does not match the pinned digest")
    return digest


def output_path():
    """Work out where entry.txt goes.

    The harness sets OUTPUT_DIR; without it, fall back to /output,
    which is where the competition expects the entry file.
    """
    folder = os.environ.get("OUTPUT_DIR") or "/output"
    return os.path.join(folder, "entry.txt")


def main():
    payload = encoded_line()
    check_line(payload)
    target = output_path()
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    # Binary mode, no newline translation: the file holds exactly the
    # forecast bytes, nothing added at the end.
    with open(target, "wb") as handle:
        handle.write(payload)
    print(f"wrote {len(payload)} bytes to {target}")


if __name__ == "__main__":
    main()
