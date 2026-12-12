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
 ("evaluate.py", "        if before >= K.SLOW_FROM and now < K.ANNUAL_MIN_GROWTH and now <= before * K.SLOW_TO_SHARE:", "        if False:"),
 ("evaluate.py", "    if mine is None or abs(mine / r[\"pe\"] - 1) > PE_TOL:", "    if False:"),
 ("evaluate.py", "            e -= e * ex / pr", "            pass"),
 ("evaluate.py", "    if listed != (r.get(\"kind\") == \"cyclical\"):", "    if False:"),
 ("rules.py", "    return all(c.passed is not False for c in cs if c.core)", "    return True"),
 ("rules.py", "        if out and not 300 <= (period_end(out[0][0]) - period_end(p)).days <= 460:", "        if False:"),
 ("rules.py", "        if \"equity negative\" in how:\n            return Check(\"roe\", G2, rule, how, False, True)", "        if False:\n            pass"),
 ("rules.py", "            return Check(\"annual_growth\", G2, rule, f\"{how}, then a profit, higher each year (a turnaround: no rate)\", True, True)", "            return _na(\"annual_growth\", G2, rule, how)"),
 ("rules.py", "    if any(by[k].passed is None for k in GATE if k in by):", "    if False:"),
 ("rules.py", "\"roe\", \"group\")", "\"roe\")"),
 ("fetch_financials.py", "    ind = industry(pages.get(\"consolidated\", \"\")) or industry(pages.get(\"standalone\", \"\"))", "    ind = industry(pages.get(\"consolidated\", \"\"))"),
 # ---- §2 weeding out, the market cycle, the P/E
 ("config.py", "SLOW_TO_SHARE = 0.50", "SLOW_TO_SHARE = 0.60"),
 ("config.py", "SLOW_TO_SHARE = 0.50", "SLOW_TO_SHARE = 0.40"),
 ("config.py", "SLOW_FROM = 0.25", "SLOW_FROM = 0.35"),
 ("config.py", "BEAR_MARKET_FALL = 0.20", "BEAR_MARKET_FALL = 0.10"),
 ("config.py", "BEAR_MARKET_FALL = 0.20", "BEAR_MARKET_FALL = 0.30"),
 ("config.py", "CORRECTION_FALL = 0.10", "CORRECTION_FALL = 0.15"),
 ("config.py", "YOUNG_CYCLES = 2", "YOUNG_CYCLES = 3"),
 ("config.py", "PE_BEGIN = (25, 50)", "PE_BEGIN = (20, 50)"),
 ("config.py", "PE_EXPANDED = (60, 115)", "PE_EXPANDED = (60, 100)"),
 ("config.py", "PE_QUARTERS = 4", "PE_QUARTERS = 3"),
 ("config.py", "PE_GROUP_MIN = 3", "PE_GROUP_MIN = 2"),
 ("config.py", '"Automobiles", "Auto Components",', '"Auto Components",'),
 ("config.py", 'CYCLICAL_INDUSTRIES = ("Iron & Steel Products",', 'CYCLICAL_INDUSTRIES = ('),
 ("config.py", '                       "Rubber", ', '                       '),
 ("rules.py", "    red = latest < K.ANNUAL_MIN_GROWTH and latest <= earlier * K.SLOW_TO_SHARE", "    red = latest <= earlier * K.SLOW_TO_SHARE"),
 ("rules.py", "    red = latest < K.ANNUAL_MIN_GROWTH and latest <= earlier * K.SLOW_TO_SHARE", "    red = latest < K.ANNUAL_MIN_GROWTH"),
 ("rules.py", "    if earlier < K.SLOW_FROM:\n        return Check(\"growth_slowing\"", "    if False:\n        return Check(\"growth_slowing\""),
 ("rules.py", "    earlier = (e2 / e0) ** (1 / (len(ys) - 2)) - 1", "    earlier = e2 / ys[-3][1] - 1"),
 ("rules.py", "    if e0 <= 0 or e2 <= 0:\n        return None, None,", "    if False:\n        return None, None,"),
 ("rules.py", "out += [eps_each_year(c), annual_growth(c), roe_check(c), roe_superior(c), stability(c), growth_slowing(c), growth_stock(c)]", "out += [eps_each_year(c), annual_growth(c), roe_check(c), roe_superior(c), stability(c), growth_stock(c)]"),
 ("rules.py", "    if is_cyclical(c):\n        return CYCLICAL", "    if False:\n        return CYCLICAL"),
 ("rules.py", "    if turnaround(c):\n        return TURNAROUND_STOCK", "    if False:\n        return TURNAROUND_STOCK"),
 ("rules.py", "    if losses and ys[-1][1] > 0:", "    if losses:"),
 ("rules.py", "    if p and yoy(c, c.eps_q, p)[1] == TURNAROUND:\n        return f\"a loss in", "    if False:\n        return f\"a loss in"),
 ("rules.py", "    return GROWTH_STOCK if g is not None and g >= K.ANNUAL_MIN_GROWTH else OTHER", "    return GROWTH_STOCK"),
 ("rules.py", "k == GROWTH_STOCK, False, g)", "True, False, g)"),
 ("rules.py", "    if g < gs[-2][1] and g < avg:", "    if g < gs[-2][1]:"),
 ("rules.py", "    if g < gs[-2][1] and g < avg:", "    if g < avg:"),
 ("rules.py", "    if k == LOSS or (k == GROWTH and g < 0):\n        return f\"{p} EPS", "    if False:\n        return f\"{p} EPS"),
 ("rules.py", "K.YOUNG_CYCLES * K.BULL_YEARS[1] * 365.25", "K.YOUNG_CYCLES * K.BULL_YEARS[0] * 365.25"),
 ("rules.py", "            if x >= lo * (1 + K.BEAR_MARKET_FALL):", "            if x >= lo:"),
 ("rules.py", "                bears[-1].update(low=d, fall=1 - x / hi)", "                pass"),
 ("rules.py", "            if x <= hi * (1 - K.BEAR_MARKET_FALL):", "            if x < hi * (1 - K.BEAR_MARKET_FALL):"),
 ("rules.py", '"bull_from": None if in_bear else bull_from,', '"bull_from": bull_from,'),
 ("rules.py", "    out[\"since_last_low\"] = last / closes[recent[\"low\"]] - 1 if recent else None", "    out[\"since_last_low\"] = last / closes[recent[\"high\"]] - 1 if recent else None"),
 ("rules.py", "        out[\"pe\"] = now[1] / e", "        out[\"pe\"] = now[1] / reported"),
 ("rules.py", "    return e * (pr - ex) / pr", "    return e"),
 ("rules.py", "close_on(c, dt.date.fromisoformat(now[0]) - dt.timedelta(days=365)), eps_4q(c, year_before(p))[0]", "close_on(c, as_of - dt.timedelta(days=365)), eps_4q(c, year_before(p))[0]"),
 ("rules.py", "close_on(c, dt.date.fromisoformat(now[0]) - dt.timedelta(days=365)), eps_4q(c, year_before(p))[0]", "close_on(c, dt.date.fromisoformat(now[0]) - dt.timedelta(days=365)), eps_4q(c, p)[0]"),
 ("rules.py", "close_on(c, dt.date.fromisoformat(now[0]) - dt.timedelta(days=365)), eps_4q(c, year_before(p))[0]", "close_on(c, dt.date.fromisoformat(now[0])), eps_4q(c, year_before(p))[0]"),
 ("rules.py", "    elif e <= 0:\n        out[\"why\"] = f\"a loss over", "    elif False:\n        out[\"why\"] = f\"a loss over"),
 ("rules.py", "    if c.late_action:\n        out[\"why\"]", "    if False:\n        out[\"why\"]"),
 ("rules.py", "    if not c.late_action and then is not None and e_then is not None and e_then > 0:", "    if then is not None and e_then is not None and e_then > 0:"),
 ("rules.py", "    if not c.late_action and then is not None and e_then is not None and e_then > 0:", "    if not c.late_action and then is not None and e_then is not None:"),
 ("rules.py", 'f"{b0}–{b1}" if x <= b1 else', 'f"{b0}–{b1}" if x < b1 else'),
 ("rules.py", 'f"{x0}–{x1}" if x <= x1 else', 'f"{x0}–{x1}" if x < x1 else'),
 ("data.py", "    xs = [x for x in c.closes if x[0] <= d]", "    xs = [x for x in c.closes if x[0] < d]"),
 ("scan.py", 'pe["pe"] < K.PE_BEGIN[0] or (pe["pe_year_ago"] is not None and pe["pe"] < pe["pe_year_ago"]))', 'pe["pe"] < K.PE_BEGIN[0])'),
 ("scan.py", '"pe_low_justified": bool(cheaper and ("decelerating" in fails or one_decel or slow)),', '"pe_low_justified": bool(cheaper),'),
 ("scan.py", '"cyclical_slowdown": bool(kind == R.CYCLICAL and hint),', '"cyclical_slowdown": bool(hint),'),
 ("scan.py", "all((k_ == R.GROWTH and g_ > 0) or k_ == R.TURNAROUND for _, g_, k_ in rising)", "all(k_ in (R.GROWTH, R.TURNAROUND) for _, g_, k_ in rising)"),
 ("scan.py", '        low = min(lst, key=lambda r: (r["pe"], r["symbol"]))', '        low = max(lst, key=lambda r: (r["pe"], r["symbol"]))'),
 ("scan.py", '        if r["industry"] and r["pe"] is not None:\n            by_ind', '        if r["industry"]:\n            by_ind'),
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
