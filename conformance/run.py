#!/usr/bin/env python3
"""一致性用例运行器：正例应 PASS，反例应 FAIL 且命中预期检查码。"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CHECK = ROOT.parent / "reference" / "check.py"

CASES = [
    ("good-lite", 0, None),
    ("bad-budget", 1, "BUD-03"),
    ("bad-index", 1, "RTE-02"),
    ("bad-duplicate-id", 1, "APR-06"),
    ("bad-first-read", 1, "BUD-02"),
    ("bad-host", 1, "HOST-01"),
    ("good-redirect", 0, None),
    ("bad-redirect", 1, "RTE-05"),
    ("legacy-approval", 0, None),
]


def main() -> int:
    failures = 0
    for name, want_code, want_text in CASES:
        case = ROOT / "cases" / name
        r = subprocess.run(
            [sys.executable, str(CHECK), "--root", str(case), "--quiet"],
            capture_output=True, text=True, encoding="utf-8", errors="replace",
        )
        ok = r.returncode == want_code
        if ok and want_text and want_text not in r.stdout:
            ok = False
        print(f"{'PASS' if ok else 'FAIL'}  {name:18s} exit={r.returncode} 期望={want_code}"
              + (f" 需含 {want_text}" if want_text else ""))
        if not ok:
            failures += 1
            print((r.stdout or r.stderr).strip()[:400])
    print(f"\n{len(CASES) - failures}/{len(CASES)} 用例通过")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
