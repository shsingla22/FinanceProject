"""Mutation check of the tests: each threshold and each rule's logic is changed in turn, in a fresh copy of the skill's
scripts (and of the fetcher), and the tests are run; a mutation no test catches has SURVIVED. The unchanged copy must
pass first.

  python3 evals/mutate.py [scratch dir]      (default: a temporary directory)
"""
import pathlib, re, shutil, subprocess, sys, tempfile
S = pathlib.Path(__file__).resolve().parents[1] / "scripts"
F = S.parents[3] / "QuarterlyResults" / "fetch_financials.py"
# (deep enough that data.py, which finds the data four folders up, can import)
M = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(tempfile.mkdtemp()) / "a" / "b" / "c" / "mut"

def fresh():
    if M.exists():
        shutil.rmtree(M)
    shutil.copytree(S, M, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(F, M / "fetch_financials.py")
    t = M / "test_skill.py"
    src = t.read_text().replace("sys.path.insert(0, str(Path(__file__).resolve().parent))", f"sys.path.insert(0, {str(M)!r})")
    src = src.replace('path = D.INDIA / "QuarterlyResults" / "fetch_financials.py"', f'path = Path({str(M / "fetch_financials.py")!r})')
    t.write_text(src)

def run():
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "test_skill.py"], cwd=M, capture_output=True, text=True)
    return sorted(set(re.findall(r"FAILED test_skill.py::(\w+)", r.stdout))), r.stdout.strip().splitlines()[-1]

fresh(); base, line = run()
print("baseline:", line)
if base or not re.fullmatch(r"\d+ passed in .*", line):
    sys.exit(f"the unchanged copy does not pass ({line}): fix that first")
MUTS = [
 ("rules.py", "    ok = (k == GROWTH and g >= K.EPS_MIN_GROWTH) or k == TURNAROUND\n    return Check(\"eps_latest\"", "    ok = (k == GROWTH and g >= 0.10) or k == TURNAROUND\n    return Check(\"eps_latest\""),
 ("config.py", "EPS_MIN_GROWTH = 0.25", "EPS_MIN_GROWTH = 0.10"),
 ("config.py", "SALES_MIN_GROWTH = 0.20", "SALES_MIN_GROWTH = 0.0"),
 ("config.py", "ROE_MIN = 0.17", "ROE_MIN = 0.05"),
 ("config.py", "MARGIN_DROP = 0.01", "MARGIN_DROP = 0.05"),
 ("config.py", "ANNUAL_MIN_GROWTH = 0.25", "ANNUAL_MIN_GROWTH = 0.05"),
 ("rules.py", "gn >= gs, True, gn - gs)", "True, True, gn - gs)"),
 ("data.py", "return base - (ex or 0.0)", "return base"),
 ("rules.py", "ok = (k == GROWTH and g > 0) or k == TURNAROUND", "ok = True"),
 ("rules.py", "len(peers) >= K.GROUP_MIN_OTHERS, True, len(peers))", "True, True, len(peers))"),
 ("rules.py", "age <= K.STALE_QUARTER_DAYS, True, age)", "True, True, age)"),
 ("data.py", 'if self.q.get("Sales", p) is not None or self.q.get("Net Profit", p) is not None:', "if True:"),
 ("rules.py", "ok = all(ys[i + 1][1] > ys[i][1]", "ok = all(ys[i + 1][1] > -1e9"),
 ("rules.py", "flags = [major(g, k) for _, g, k in last2]", "flags = [False for _ in last2]"),
 ("rules.py", "g - avg > K.ACCEL_MIN_STEP, False, g - avg)", "True, False, g - avg)"),
 ("rules.py", "mad <= K.STABILITY_MAX, False, mad)", "True, False, mad)"),
 ("rules.py", "ok = ch <= K.DILUTION or", "ok = True or"),
 ("rules.py", "up(e4) and up(s4), False)", "True, False)"),
 ("data.py", "                    eps[p] = eps[p] / ratio\n            c.restated", "                    eps[p] = eps[p]\n            c.restated"),
 ("data.py", "            eps[p] = eps[p] / ratio\n            done.append", "            eps[p] = eps[p]\n            done.append"),
 ("config.py", "LISTING_RATIO_MIN = 1.8", "LISTING_RATIO_MIN = 1.3"),
 ("data.py", "            s.lines[usual] = s.lines[theirs]", "            pass"),
 ("fetch_financials.py", "key = (last_result(sec) or dt.date.min, n_results(sec))", "key = (n_results(sec),)"),
 ("fetch_financials.py", "vals[i - 1] if 0 <= i - 1 < len(vals) else None for i in idx", "vals[i] if 0 <= i < len(vals) else None for i in idx"),
 ("fetch_financials.py", 'if not out and slug is None and (other := renamed_page(symbol)):', 'if False:'),
 ("evaluate.py", "if any(a < ex <= b for ex, _ in acts):", "if False:"),
 ("evaluate.py", "rounding = 100 * (0.5 + 0.5 * abs(now) / then) / then", "rounding = 1e9"),
 ("evaluate.py", "            if abs(mine - opm) > OPM_TOL + rounding:", "            if False:"),
 ("evaluate.py", "        if g is None or g < K.EPS_MIN_GROWTH:", "        if False:"),
 ("evaluate.py", "            if abs(tot - yr) > SUM_TOL * abs(yr) + 2:", "            if False:"),
 ("rules.py", "    return all(c.passed is not False for c in cs if c.core)", "    return True"),
 ("rules.py", "        if out and not 300 <= (period_end(out[0][0]) - period_end(p)).days <= 460:", "        if False:"),
 ("rules.py", "        if \"equity negative\" in how:\n            return Check(\"roe\", G2, rule, how, False, True)", "        if False:\n            pass"),
 ("rules.py", "            return Check(\"annual_growth\", G2, rule, f\"{how}, then a profit, higher each year (a turnaround: no rate)\", True, True)", "            return _na(\"annual_growth\", G2, rule, how)"),
 ("rules.py", "    if any(by[k].passed is None for k in GATE if k in by):", "    if False:"),
 ("rules.py", "\"roe\", \"group\")", "\"roe\")"),
 ("fetch_financials.py", "    ind = industry(pages.get(\"consolidated\", \"\")) or industry(pages.get(\"standalone\", \"\"))", "    ind = industry(pages.get(\"consolidated\", \"\"))"),
]
survived = 0
for f, a, b in MUTS:
    fresh()
    p = M / f; src = p.read_text()
    if a not in src:
        print(f"!! target not found in {f}: {a[:60]!r}"); survived += 1; continue
    p.write_text(src.replace(a, b, 1))
    failed, line = run()
    if not failed and "error" in line:
        failed = [f"(error: {line})"]
    tag = "caught" if failed else "SURVIVED"
    survived += not failed
    print(f"{tag:8} {f}: {a.strip()[:55]!r} → {len(failed)} test(s): {', '.join(t.replace('test_', '') for t in failed[:3])}")
print(f"{len(MUTS)} mutations, {survived} survived")
sys.exit(1 if survived else 0)
