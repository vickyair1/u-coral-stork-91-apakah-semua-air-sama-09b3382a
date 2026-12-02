#!/usr/bin/env python3
"""Entry for make.fun bounty u-coral-stork-91-apakah-semua-air-sama-09b3382a.

Writes one line answering "Apakah semua air sama?" to /output/entry.txt.

Sealed gate (kit RULES.txt): /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space. This program validates that gate locally
before writing, byte-exactly and deterministically (no trailing newline).
"""
import os
from pathlib import Path

LINE = "Tidak. Air tak pernah pulang kosong: ia jadi apa yang disentuhnya — di sawah jadi panen, di jemuran jadi bencana."


def validate(line: str) -> bytes:
    data = line.encode("utf-8")
    assert data.decode("utf-8") == line, "line must round-trip as UTF-8"
    assert 1 <= len(line) <= 140, f"gate: 1-140 characters, got {len(line)}"
    assert line.strip(), "gate: not only white space"
    assert line == line.strip(), "no edge padding"
    assert "\n" not in line and "\r" not in line, "single line only"
    assert "http" not in line and "www." not in line, "no links"
    # Brief-specific: the line must both answer same/not-same AND carry its why
    # (judge criterion 1: a one-line answer to whether all water is the same
    # and why, with a reason).
    assert line.startswith("Tidak."), "answers not-the-same up front"
    assert "jadi apa yang disentuhnya" in line, "why: water becomes what it touches"
    assert "di sawah jadi panen" in line, "why, proof 1: rice field"
    assert "di jemuran jadi bencana" in line, "why, proof 2 + punch: laundry"
    assert line.endswith("bencana."), "closes on the punch"
    return data


def main() -> None:
    data = validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(data)


if __name__ == "__main__":
    main()
