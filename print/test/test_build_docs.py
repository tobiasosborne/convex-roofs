"""Which documents `node print/build.mjs --all` builds: every registered document whose HTML
exists, the many-copy account (manycopy-paper, CR 10) among them.

    bin/light -- .venv/bin/python -m pytest -q print/test/test_build_docs.py
"""
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OPTIONAL = ["overview", "rebit-paper", "rebit-summary", "algorithm-summary", "manycopy-paper", "book-notes"]


def listed(root: Path) -> list[str]:
    out = subprocess.run(["node", str(REPO / "print" / "build.mjs"), "--all", "--list", f"--root={root}"],
                         check=True, capture_output=True, text=True, cwd=REPO)
    return out.stdout.split()


def test_all_includes_every_optional_document_whose_html_exists(tmp_path):
    (tmp_path / "print").mkdir()
    for d in OPTIONAL:
        (tmp_path / "print" / f"{d}.html").write_text("<!doctype html>")
    docs = listed(tmp_path)
    for d in OPTIONAL:
        assert d in docs, docs


def test_all_skips_an_optional_document_without_html(tmp_path):
    (tmp_path / "print").mkdir()
    docs = listed(tmp_path)
    assert "manycopy-paper" not in docs and "algorithm-summary" not in docs, docs
    assert {"dictionary", "summary", "plan"} <= set(docs), docs
