#!/usr/bin/env python3
"""Fail loudly when a vendored LLP file drifts from its pinned sha256.

Pins live in doc/vendor.md. When the sibling checkouts (../llp-protocol,
../llp-spec) are present, the same files are also compared byte for byte with
the upstream copies so a stale pin cannot hide an upstream move.
"""

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# local file -> (pinned sha256, upstream file relative to ROOT)
PINNED = {
    "src/llp_v4.h": (
        "62a1e9cc6fe997056d1c7c5626f8811b542373cf9211dd1066bd3814926b5032",
        "../llp-protocol/include/llp_v4.h",
    ),
    "src/llp_v4_rel.h": (
        "f5a6c4d0b6a22b5c83a67f962a54ef5567cb77b9521e2796dd44f204cf2baaaa",
        "../llp-protocol/include/llp_v4_rel.h",
    ),
    "scripts/llp.py": (
        "ccef6496391c39f7d8dae06e39cf6173c8e7d03780895f1c5f51758f1a51935c",
        "../llp-spec/reference/llp_v4.py",
    ),
    "scripts/llp_rel.py": (
        "a6161a5188d668c48a009bc0b82aabdcc1cd2ff38fb79f69f4b2aeec605fd4c2",
        "../llp-spec/reference/llp_v4_rel.py",
    ),
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    failures = 0
    for local, (expected, upstream) in sorted(PINNED.items()):
        path = ROOT / local
        if not path.is_file():
            print(f"FAIL  {local}: missing")
            failures += 1
            continue
        actual = sha256(path)
        if actual == expected:
            print(f"ok    {local} matches its pin")
        else:
            print(f"FAIL  {local}: sha256 {actual} != pinned {expected}")
            failures += 1
        upstream_path = (ROOT / upstream).resolve()
        if upstream_path.is_file():
            if sha256(upstream_path) == actual:
                print(f"ok    {local} equals {upstream}")
            else:
                print(f"FAIL  {local} differs from {upstream}")
                failures += 1
        else:
            print(f"skip  {upstream} not present (upstream comparison skipped)")
    if failures:
        print(f"vendor check FAILED ({failures} mismatch(es))")
        return 1
    print("ok    vendored LLP files match their pins")
    return 0


if __name__ == "__main__":
    sys.exit(main())
