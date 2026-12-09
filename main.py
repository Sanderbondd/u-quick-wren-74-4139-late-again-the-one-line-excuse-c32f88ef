#!/usr/bin/env python3
"""Entry for "Late Again: The One-Line Excuse-Off"
(make.fun bounty u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef)

Writes one funny excuse for walking in late to
$MAKEFUN_OUTPUT_DIR/entry.txt, or /output/entry.txt when the variable
is unset. Python 3.13, standard library only, no network.
"""

import hashlib
import os
import sys

ENTRY = "Sorry I'm late \u2014 my cat sat on my laptop mid-update, and I couldn't leave until she agreed to the terms and conditions."

# Usage: python3 main.py [--help]
# Writes the one-line excuse to $MAKEFUN_OUTPUT_DIR/entry.txt
# (or /output/entry.txt when the variable is unset).
if "--help" in sys.argv:
    print("Usage: python3 main.py [--help]")
    print(
        "Writes the one-line late excuse to "
        "$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt)."
    )
    sys.exit(0)

# The brief's gate: the entry line must be 1-140 characters and not
# only whitespace. Fail loudly instead of silently writing an entry
# that cannot pass.
if not 1 <= len(ENTRY) <= 140 or not ENTRY.strip():
    print(
        f"error: entry line must be 1-140 non-whitespace characters, "
        f"got {len(ENTRY)}",
        file=sys.stderr,
    )
    sys.exit(1)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
out_path = os.path.join(out_dir, "entry.txt")
with open(out_path, "w", encoding="utf-8", newline="") as f:
    f.write(ENTRY)

# Post-write verification: read the entry back as raw bytes and
# assert byte-for-byte equality with the intended line's UTF-8
# encoding. Any mismatch (truncation, extra newline, re-encoding)
# fails loudly instead of silently shipping a wrong entry.
expected_bytes = ENTRY.encode("utf-8")
with open(out_path, "rb") as f:
    written_bytes = f.read()
if written_bytes != expected_bytes:
    print(
        f"error: entry.txt does not match the intended entry byte-for-byte "
        f"(wrote {len(written_bytes)} bytes, expected "
        f"{len(expected_bytes)} bytes)",
        file=sys.stderr,
    )
    sys.exit(1)
written = written_bytes.decode("utf-8")
if "\n" in written:
    print("error: written entry must be a single line, no newline", file=sys.stderr)
    sys.exit(1)
if not 1 <= len(written) <= 140 or not written.strip():
    print(
        f"error: written entry is {len(written)} characters, outside 1-140",
        file=sys.stderr,
    )
    sys.exit(1)
digest = hashlib.sha256(written_bytes).hexdigest()
print(
    f"wrote {out_path} ({len(written)} characters, "
    f"{len(written_bytes)} bytes, sha256 {digest}, verified)"
)
