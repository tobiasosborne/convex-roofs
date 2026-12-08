"""Puts src/co-grid on sys.path for the co-grid tests."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "src" / "co-grid"))
