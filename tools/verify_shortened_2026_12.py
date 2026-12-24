#!/usr/bin/env python3
"""Verify all 29 shortened proofs under proofs/shortened_2026-12/ (v1.3.0):
  - SHA256SUMS integrity and agreement with the original premises and goals
  - Vendored LADR-2009-11A Prover9 banner & THEOREM PROVED
  - Zero demodulation (New_demodulators=0, Demod_rewrites=0) on all 4 equational proofs
  - Strict Wos purity on all 7 C/N circle legs (none of the 5 non-endpoint 21-symbol axioms appear)
  - Optional --replay: re-run all 29 .in files afresh with vendored Prover9 2009-11A
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SHORT_ROOT = REPO / "proofs" / "shortened_2026-12"
P9_ROOT = SHORT_ROOT / "prover9"
PROVER9 = REPO / "vendor" / "prover9-2009-11A" / "bin" / "macos-arm64" / "prover9"

OFFICIAL_ROOT = REPO / "proofs" / "official" / "prover9"
OFFICIAL_CN = OFFICIAL_ROOT / "condensed_detachment" / "CN"
CIRCLE_ENDPOINTS = {
    1: ("Meredith", "cand65"),
    2: ("cand65", "cand112"),
    3: ("cand112", "cand79"),
    4: ("cand79", "cand44"),
    5: ("cand44", "cand8"),
    6: ("cand8", "cand121"),
    7: ("cand121", "Meredith"),
}


def fail(msg: str) -> None:
    raise RuntimeError(msg)


def term_to_polish_canon(s: str) -> str:
    s = s.strip()
    if s.startswith("t(") and s.endswith(")"):
        s = s[2:-1].strip()
    i = 0
    variables: dict[str, str] = {}

    def consume(token: str) -> None:
        nonlocal i
        if not s.startswith(token, i):
            fail(f"expected {token!r} at offset {i} in {s}")
        i += len(token)

    def parse() -> str:
        if s.startswith("i(", i):
            consume("i(")
            left = parse()
            consume(",")
            right = parse()
            consume(")")
            return "C" + left + right
        if s.startswith("n(", i):
            consume("n(")
            arg = parse()
            consume(")")
            return "N" + arg
        match = re.match(r"[A-Z][A-Za-z0-9_]*", s[i:])
        if not match:
            fail(f"expected a C/N term at offset {i} in {s}")
        name = match.group()
        consume(name)
        return variables.setdefault(name, chr(97 + len(variables)))

    s = "".join(s.split())
    result = parse()
    if i != len(s):
        fail(f"trailing text in term: {s}")
    return result


def problem_statement(path: Path) -> dict[str, str]:
    """Compare the formula lists used in these inputs, ignoring hints and labels."""
    text = re.sub(r"%[^\n]*", "", path.read_text(encoding="utf-8"))
    blocks = re.findall(r"formulas\((\w+)\)\.(.*?)end_of_list\.", text, re.S)
    names = sorted(name for name, _ in blocks)
    if names not in (["assumptions", "goals", "hints"], ["goals", "hints", "sos"]):
        fail(f"unexpected formula lists in {path}")
    return {
        name: re.sub(r"\s+|#\s*label\([^)]*\)", "", formulas)
        for name, formulas in blocks if name != "hints"
    }


def circle_axioms() -> dict[str, str]:
    """Take both endpoints from the published inputs, checking the whole cycle."""
    result = {}
    for leg, endpoints in CIRCLE_ENDPOINTS.items():
        official = OFFICIAL_CN / f"wos_pure_circle_CN_{leg}.in"
        problem = official.read_text().split("formulas(hints).", 1)[0]
        units = re.findall(r"^\s*(t\(.+?\))(?= #|\.)", problem, re.M)
        if len(units) != 2:
            fail(f"expected an axiom and a goal in {official}")
        for name, unit in zip(endpoints, units):
            formula = term_to_polish_canon(unit)
            if len(formula) != 21 or result.setdefault(name, formula) != formula:
                fail(f"inconsistent endpoint for {name} in {official}")
    if len(set(result.values())) != 7:
        fail("expected seven distinct circle axioms")
    return result


def check_wos_purity(txt: str, leg: int, origin: str, *, cd: bool = False) -> None:
    axioms = circle_axioms()
    src, dst = CIRCLE_ENDPOINTS[leg]
    if cd:
        formulas = []
        for word in re.findall(r"^\s*\d+\.\s+(\w+)\s+<", txt, re.M):
            variables = {}
            formulas.append("".join(
                c if c in "CN" else variables.setdefault(c, chr(97 + len(variables)))
                for c in word
            ))
        if len(formulas) != txt.count("[D ") + 1:
            fail(f"unparsed CD Machine step in {origin}")
    else:
        block = re.search(r"={5,} PROOF ={5,}(.*?)={5,} end of proof ={5,}", txt, re.S)
        if not block:
            fail(f"no PROOF block in {origin}")
        proof = block.group(1)
        units = re.findall(r"^\s*\d+\s+(t\(.+?\))(?: # label\(\w+\))?\.\s+\[(?:assumption\]|hyper\()", proof, re.M)
        if len(units) != proof.count("[hyper(") + 1:
            fail(f"unparsed Prover9 step in {origin}")
        formulas = [term_to_polish_canon(unit) for unit in units]
    if not formulas or formulas[0] != axioms[src] or formulas[-1] != axioms[dst]:
        fail(f"wrong endpoints for {src} to {dst} in {origin}")
    for name, formula in axioms.items():
        if name not in (src, dst) and formula in formulas:
            fail(f"Wos purity violation in {origin}: derived forbidden axiom {name}")


def verify_checksums() -> int:
    sf = SHORT_ROOT / "SHA256SUMS"
    checked = set()
    for lineno, raw in enumerate(sf.read_text(encoding="utf-8").splitlines(), 1):
        line = raw.strip()
        if not line:
            continue
        expected, rel = line.split(maxsplit=1)
        if rel in checked:
            fail(f"duplicate entry on line {lineno} of {sf}")
        p = SHORT_ROOT / rel
        if not p.is_file():
            fail(f"missing file: {p}")
        actual = hashlib.sha256(p.read_bytes()).hexdigest()
        if actual != expected:
            fail(f"checksum mismatch: {p}")
        checked.add(rel)
    expected_files = {"README.md"}
    for original in OFFICIAL_ROOT.rglob("*.in"):
        short = P9_ROOT / original.relative_to(OFFICIAL_ROOT)
        auxiliary = (f"paramod_machine/{original.stem}.paramod.out"
                     if "equational" in original.relative_to(OFFICIAL_ROOT).parts
                     else f"cd_machine/{original.stem}.cd.out")
        expected_files.add(auxiliary)
        expected_files.add(short.relative_to(SHORT_ROOT).as_posix())
        expected_files.add(short.with_suffix(".out").relative_to(SHORT_ROOT).as_posix())
    if checked != expected_files:
        fail(f"unexpected or missing checksum entries: {sorted(checked ^ expected_files)}")
    return len(checked)


def verify_saved_output(in_path: Path, out_path: Path) -> None:
    txt = out_path.read_text(encoding="utf-8", errors="replace")
    if "Prover9 (64) version 2009-11A, November 2009." not in txt:
        fail(f"wrong Prover9 banner: {out_path}")
    if "THEOREM PROVED" not in txt:
        fail(f"not proved: {out_path}")
    if "equational" in in_path.relative_to(P9_ROOT).parts:
        if "New_demodulators=0" not in txt or "Demod_rewrites=0" not in txt:
            fail(f"equational replay used demodulation: {out_path}")
    m = re.match(r"wos_pure_circle_CN_(\d+)\.out$", out_path.name)
    if m:
        leg = int(m.group(1))
        check_wos_purity(txt, leg, str(out_path))
        cd_path = SHORT_ROOT / "cd_machine" / f"{in_path.stem}.cd.out"
        check_wos_purity(cd_path.read_text(), leg, str(cd_path), cd=True)


def replay_one(in_path: Path) -> tuple[Path, bool, str]:
    r = subprocess.run([str(PROVER9), "-f", str(in_path)], cwd=REPO, capture_output=True, text=True, check=False)
    out = r.stdout + r.stderr
    ok = (r.returncode == 0 and "Prover9 (64) version 2009-11A, November 2009." in out
          and "THEOREM PROVED" in out)
    if "equational" in in_path.relative_to(P9_ROOT).parts:
        ok = ok and "New_demodulators=0" in out and "Demod_rewrites=0" in out
    circle = re.fullmatch(r"wos_pure_circle_CN_(\d+)", in_path.stem)
    if circle:
        check_wos_purity(out, int(circle.group(1)), f"replay of {in_path}")
    # Check the length reported by the archived version of Prover9.
    saved_m = re.search(r"Length of proof is (\d+)\.", in_path.with_suffix(".out").read_text())
    fresh_m = re.search(r"Length of proof is (\d+)\.", out)
    if not (saved_m and fresh_m and saved_m.group(1) == fresh_m.group(1)):
        ok = False
    return in_path, ok, out[-1500:]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--replay", action="store_true", help="re-run all 29 shortened Prover9 inputs afresh")
    ap.add_argument("--jobs", type=int, default=2)
    args = ap.parse_args()

    n_chk = verify_checksums()
    inputs = sorted(P9_ROOT.rglob("*.in"))
    if len(inputs) != 29:
        fail(f"expected 29 shortened Prover9 inputs, found {len(inputs)}")
    for inp in inputs:
        original = OFFICIAL_ROOT / inp.relative_to(P9_ROOT)
        if problem_statement(inp) != problem_statement(original):
            fail(f"premises or goals differ from the canonical input: {inp}")
        outp = inp.with_suffix(".out")
        if not outp.is_file():
            fail(f"missing output for {inp}")
        verify_saved_output(inp, outp)

    print(f"OK: {n_chk} checksums in proofs/shortened_2026-12/SHA256SUMS")
    print("OK: all 29 premises and goals match the canonical problems")
    print("OK: 29 saved shortened Prover9 2009-11A proofs (all equational dem=0; all 7 circle legs strictly Wos-pure)")

    if args.replay:
        fails = []
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as ex:
            for inp, ok, tail in ex.map(replay_one, inputs):
                print(f"{'PASS' if ok else 'FAIL'}: {inp.relative_to(REPO)}")
                if not ok:
                    fails.append((inp, tail))
        if fails:
            for inp, tail in fails:
                print(f"\n--- {inp} ---\n{tail}", file=sys.stderr)
            fail(f"{len(fails)} fresh replay(s) failed")
        print(f"OK: {len(inputs)} fresh Prover9 2009-11A replays match saved lengths exactly!")


if __name__ == "__main__":
    main()
