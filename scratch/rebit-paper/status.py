"""Every status word in rebit/paper.md, generated from dag.md (so a later acceptance is one rerun).

Question: which rebit nodes does dag.md call accepted, which passed a review without formal acceptance,
and which are unreviewed; and does every status word in the paper say exactly that?
Command (repo root): .venv/bin/python -I scratch/rebit-paper/status.py          (rewrite the paper in place)
                     .venv/bin/python -I scratch/rebit-paper/status.py --check --file F  (check another copy)
                     .venv/bin/python -I scratch/rebit-paper/status.py --check  (only report; exit 1 on a mismatch)
                     .venv/bin/python -I scratch/rebit-paper/status.py --file rebit/summary.md  (rewrite the summary)
                     .venv/bin/python -I scratch/rebit-paper/status.py --check --file rebit/summary.md
The same rules serve rebit/summary.md (a file named summary.md): its ledger is the stretch from **Reviewed:**
to the next **Not yet done:**, and its opening sentence on "accepted" / "not yet reviewed" is generated too;
both are set aside like the paper's ledger. Nodes cited may be rb-* or rf-* (dag.md says which are accepted).

Rules. A status word in the paper is one of the three phrases in WORD below, and it belongs to the nearest
node citation [rb-...]{.node} before it in the same paragraph with no other node citation in between.
The paragraph of section 14 that starts with **Reviewed.** (the ledger) is set aside first, regenerated
whole and never counted as a tied word. --check fails on any changed word, on a missing or repeated
ledger, and on any status word outside the ledger that is not tied to a node. With --file the file is
read and (without --check) rewritten; the paper is touched only when it is the file.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DAG = (ROOT / "dag.md").read_text()
PAPER_PATH = ROOT / "rebit" / "paper.md"
NODE = r"(?:rb|rf)-[a-z]+"

WORD = {
    "accepted": "**accepted**",
    "reviewed": "*reviewed, not yet formally accepted*",
    "open": "*not yet reviewed*",
}


def node_status():
    out = {}
    for line in DAG.splitlines():
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)]  # cells may hold escaped pipes
        if len(cells) < 6 or not re.fullmatch(NODE, cells[1]):
            continue
        status = cells[4]
        if "**accepted**" in status:
            out[cells[1]] = "accepted"
        elif re.search(r"\bACCEPT\b", status):
            out[cells[1]] = "reviewed"
        elif cells[1] != "rb-numerics":
            out[cells[1]] = "open"
    return out


STATUS = node_status()
ANY_WORD = "|".join(re.escape(w) for w in WORD.values())
# between the citation and its word: no paragraph break and no other node citation
PAT = re.compile(r"\[(" + NODE + r")\]\{\.node\}((?:(?!\n\n|\]\{\.node\}).)*?)(" + ANY_WORD + ")", re.S)
LEDGER = re.compile(r"^\*\*Reviewed\.\*\*.*?(?=\n\n)", re.S | re.M)
S_LEDGER = re.compile(r"\*\*Reviewed:\*\*.*?(?= \*\*Not yet done:\*\*)", re.S)
_OPEN_TEXT = (r"(?:Statements that have passed an independent review are marked \*\*accepted\*\*; "
              r"every other one is \*not yet reviewed\*\.|Every statement below is marked "
              r"\*\*accepted\*\*; one not yet reviewed would say so\.)")
S_OPEN = re.compile(_OPEN_TEXT.replace(" ", r"\s+"))  # the source may wrap the sentence anywhere
NUM = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine",
       10: "ten", 11: "eleven", 12: "twelve"}


def ledger():
    names = lambda s: [n for n in STATUS if n.startswith("rb-") and STATUS[n] == s]
    node = lambda n: f"[{n}]{{.node}}"
    join = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else "".join(xs)
    parts = []
    acc = names("accepted")
    if acc:
        parts.append(f"{join([node(n) for n in acc])} are **accepted** in `dag.md`: an independent reviewer "
                     "from another model provider accepted the proof.")
    rev = names("reviewed")
    if rev:
        parts.append(f"{join([node(n) for n in rev])} passed its review (ACCEPT) but is still being finished, "
                     "so it is *reviewed, not yet formally accepted*.")
    opn = names("open")
    if opn:
        parts.append(f"{join([node(n) for n in opn])} {'is' if len(opn) == 1 else 'are'} *not yet reviewed*.")
    return "**Reviewed.** " + " ".join(parts) + (" Every status word in this paper is generated from `dag.md` by "
            "`scratch/rebit-paper/status.py`. **This paper itself** had three independent readings by a model from "
            "another provider; the third found no false statement once the eleven sentence edits it named were made, "
            "and they are made here.")


def s_ledger():
    rb = [n for n in STATUS if n.startswith("rb-")]
    node = lambda n: f"[{n}]{{.node}}"
    join = lambda xs: ", ".join(xs[:-1]) + " and " + xs[-1] if len(xs) > 1 else "".join(xs)
    acc = [n for n in rb if STATUS[n] == "accepted"]
    rev = [n for n in rb if STATUS[n] == "reviewed"]
    opn = [n for n in rb if STATUS[n] == "open"]
    if len(acc) == len(rb):
        return (f"**Reviewed:** all {NUM[len(rb)]} rebit theory nodes are **accepted** in `dag.md`, each by "
                "a reviewer from another provider.")
    parts = []
    if acc:
        parts.append(f"{join([node(n) for n in acc])} {'is' if len(acc) == 1 else 'are'} **accepted**, each by a "
                     "reviewer from another model provider.")
    if rev:
        parts.append(f"{join([node(n) for n in rev])} {'is' if len(rev) == 1 else 'are'} *reviewed, not yet "
                     "formally accepted*.")
    if opn:
        parts.append(f"{join([node(n) for n in opn])} {'is' if len(opn) == 1 else 'are'} *not yet reviewed*.")
    return "**Reviewed:** " + " ".join(parts)


def s_open():
    if all(v == "accepted" for k, v in STATUS.items() if k.startswith("rb-")):
        return ("Every statement below is marked **accepted**; one not yet reviewed would say so.")
    return ("Statements that have passed an independent review are marked **accepted**; every other one is "
            "*not yet reviewed*.")


def main():
    path = Path(sys.argv[sys.argv.index("--file") + 1]) if "--file" in sys.argv else PAPER_PATH
    text = path.read_text()
    # regions set aside and regenerated whole: (pattern, generator, placeholder)
    if path.name == "summary.md":
        regions = [(S_OPEN, s_open, "\x00OPEN\x00"), (S_LEDGER, s_ledger, "\x00LEDGER\x00")]
    else:
        regions = [(LEDGER, ledger, "\x00LEDGER\x00")]
    counts = [len(pat.findall(text)) for pat, _, _ in regions]
    k = counts[-1]
    body = text
    for pat, _, hold in regions:
        body = pat.sub(hold, body, count=1)
    bad, tied = [], []

    def fix(mt):
        tied.append(mt.start(3))
        want = WORD[STATUS[mt.group(1)]]
        if mt.group(3) != want:
            bad.append(f"{mt.group(1)}: '{mt.group(3)}' -> '{want}'")
        return mt.group(0)[: -len(mt.group(3))] + want

    new = PAT.sub(fix, body)  # positions in tied refer to body
    for _, gen, hold in regions:
        new = new.replace(hold, gen())
    untied = [w.start() for w in re.finditer(ANY_WORD, body) if w.start() not in set(tied)]
    print("dag.md:", ", ".join(f"{a} {b}" for a, b in STATUS.items()))
    print(f"status words tied to a node: {len(tied)}; changed: {len(bad)}; ledger found: {k}; "
          f"words not tied to a node: {len(untied)}")
    for b in bad:
        print("  ", b)
    for i in untied:
        line = body.count("\n", 0, i) + 1
        print(f"   untied status word at source line {line}: ...{body[max(0, i - 60):i + 14]!r}")
    if "--check" in sys.argv:
        sys.exit(1 if bad or untied or any(c != 1 for c in counts) or new != text else 0)
    if untied or any(c != 1 for c in counts):
        sys.exit("refusing to rewrite: tie every status word to a node citation and keep one ledger")
    path.write_text(new)


main()
