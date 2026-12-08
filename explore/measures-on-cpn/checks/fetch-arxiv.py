"""Archive a named open arXiv reference, waiting after every request.
Command: bin/light -- .venv/bin/python scratch/measures-on-cpn/fetch-arxiv.py quant-ph/0306078 devetak-2003-distillation-quant-ph-0306078
"""
from html import unescape
from pathlib import Path
import re
import subprocess
import sys
import time
from urllib.request import Request, urlopen

identifier, directory = sys.argv[1:]
dest = Path(__file__).resolve().parents[2] / "refs" / directory
dest.mkdir(exist_ok=True)
if any(dest.iterdir()):
    raise SystemExit('Existing source folder has files. Use the archived edition.')
def get(url):
    try:
        with urlopen(Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as response:
            return response.read()
    finally:
        time.sleep(3.2)
pdf = get("https://arxiv.org/pdf/" + identifier)
if not pdf.startswith(b"%PDF-"):
    raise ValueError("arXiv did not return a PDF")
(dest / "paper.pdf").write_bytes(pdf)
subprocess.run(["pdftotext","-layout",dest / "paper.pdf",dest / "paper.txt"], check=True)
html = get("https://arxiv.org/abs/" + identifier).decode()
def clean(s):
    return " ".join(unescape(re.sub(r"<[^>]*>", " ", s)).split())
def match(p):
    m = re.search(p,html,re.S | re.I)
    return clean(m[1]) if m else "not listed"
lines = [match(r'<h1 class="title[^"]*"[^>]*>(.*?)</h1>'),match(r'<div class="authors"[^>]*>(.*?)</div>'),match(r'<div class="submission-history"[^>]*>(.*?)</div>'),"Journal: " + match(r'<td class="tablecell jref"[^>]*>(.*?)</td>'),"DOI: " + match(r'<td class="tablecell doi"[^>]*>(.*?)</td>'),"Source: https://arxiv.org/abs/"+identifier, match(r'<blockquote class="abstract[^"]*"[^>]*>(.*?)</blockquote>')]
version = re.search(r"arXiv:\s*" + re.escape(identifier) + r"v(\d+)", (dest/"paper.txt").read_text()[:10000])
if version is None:
    raise ValueError("Check the archived version against the PDF.")
lines[2] = "arXiv: "+identifier+"v"+version[1]
lines[4] = re.sub(r" Focus to learn.*","",lines[4])
(dest / "abstract.txt").write_text("\n".join(lines)+"\n")
print("\n".join(lines[:6]))
