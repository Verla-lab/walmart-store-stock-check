"""Replay the documented command and compare its complete output."""

import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
for expected, args in [
    ("report.csv", ["src/check.py", "examples/basket.csv", "examples/stock.csv"]),
    (
        "report.json",
        [
            "src/check.py",
            "examples/basket.csv",
            "examples/stock.csv",
            "--format",
            "json",
        ],
    ),
]:
    actual = subprocess.check_output([sys.executable, "-B", *args], cwd=root, text=True)
    if actual != (root / "examples" / expected).read_text(encoding="utf-8"):
        raise SystemExit(f"output differs from {expected}")
    print(f"{expected}: OK")
