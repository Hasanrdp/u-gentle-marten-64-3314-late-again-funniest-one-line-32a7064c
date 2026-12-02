#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — make.fun entry
u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.

Writes one line to /output/entry.txt: the funniest one-line excuse for
being late to work. Pure standard library, deterministic: the same bytes
on every run, checked against a pinned hash and byte count before the
program reports success.

The line: a front door that demands a reference before letting its owner
out. No alarm, no traffic, no dog — the door has become a landlord.
"""

import hashlib
import sys
from pathlib import Path

LINE = "Sorry I'm late \u2014 my front door asked for a reference before it would let me out."

EXPECTED_SHA256 = "91c47f72d363f362f30ed04b043651792b5c17ead976400a922c0928d7a375e6"
EXPECTED_BYTES = 83
EXPECTED_CHARS = 80


def prepare_output() -> bytes:
    """The entry text as bytes: the line plus one trailing newline."""
    text = LINE + "\n"
    assert len(LINE) == EXPECTED_CHARS, "entry line must be 80 characters"
    assert 1 <= len(text) <= 159, "entry file must be 1-159 characters"
    assert len(text.encode("utf-8")) == EXPECTED_BYTES
    return text.encode("utf-8")


def check_gate(path: Path, data: bytes) -> str:
    """The kit gate, applied to the bytes we just wrote: UTF-8 text of
    1 to 159 characters, not only white space. Returns the decoded text."""
    text = data.decode("utf-8")
    stripped = text.strip()
    if not 1 <= len(text) <= 159:
        raise SystemExit(f"gate: {len(text)} characters, need 1-159")
    if not stripped:
        raise SystemExit("gate: entry is only white space")
    if stripped != LINE:
        raise SystemExit("gate: entry text drifted from the pinned line")
    return text


def verify(path: Path, data: bytes) -> None:
    """Read the file back and prove it is exactly the pinned entry."""
    written = path.read_bytes()
    if written != data:
        raise SystemExit(f"read-back mismatch: {path} differs from memory")
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"sha256 mismatch: got {digest}")
    check_gate(path, written)


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_dir = Path(argv[0]) if argv else Path("/output")
    path = out_dir / "entry.txt"
    data = prepare_output()
    out_dir.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    verify(path, data)
    print(f"wrote {path} ({len(data)} bytes, sha256 {EXPECTED_SHA256[:12]}...)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
