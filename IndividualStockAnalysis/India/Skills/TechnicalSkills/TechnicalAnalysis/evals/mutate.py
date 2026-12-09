"""Mutation check of the tests: each number and each rule this skill adds is changed in turn, in a fresh copy of its
scripts (and of the results-dates fetcher), and the tests are run; a mutation no test catches has SURVIVED. The
unchanged copy must pass first. The two skills this one combines are not copied or changed: the copy uses them where
they are.

  python3 evals/mutate.py [scratch dir]      (default: a temporary directory)
"""
import pathlib, re, shutil, subprocess, sys, tempfile
S = pathlib.Path(__file__).resolve().parents[1] / "scripts"
F = S.parents[3] / "QuarterlyResults" / "fetch_result_dates.py"
M = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(tempfile.mkdtemp()) / "mut"

def fresh():
    if M.exists():
        shutil.rmtree(M)
    shutil.copytree(S, M, ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(F, M / "fetch_result_dates.py")
    k = M / "skills.py"                      # the copy finds the two skills and the data where the real scripts are
    src = k.read_text()
    assert "HERE = Path(__file__).resolve().parent\n" in src
    k.write_text(src.replace("HERE = Path(__file__).resolve().parent\n", f"HERE = Path({str(S)!r})\n"))
    t = M / "test_skill.py"
    src = t.read_text()
    old = 'FD = _module("fetch_result_dates", INDIA / "QuarterlyResults" / "fetch_result_dates.py")'
    assert old in src
    t.write_text(src.replace(old, f'FD = _module("fetch_result_dates", Path({str(M / "fetch_result_dates.py")!r}))'))

def run():
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "test_skill.py"], cwd=M, capture_output=True, text=True)
    out = r.stdout.strip().splitlines()
    return sorted(set(re.findall(r"(?:FAILED|ERROR) test_skill.py::(\w+)", r.stdout))), (out[-1] if out else r.stderr.strip()[-200:])

fresh(); base, line = run()
print("baseline:", line)
if base or not re.fullmatch(r"\d+ passed in .*", line):
    sys.exit(f"the unchanged copy does not pass ({line}): fix that first")
MUTS = [
 # ---- the numbers
 ("settings.py", 'MARKET_CLOSE = "15:30:00"', 'MARKET_CLOSE = "23:59:59"'),
 ("settings.py", "ON_RESULTS_SESSIONS = 5", "ON_RESULTS_SESSIONS = 10"),
 ("settings.py", "SAME_BREAKOUT_SESSIONS = 5", "SAME_BREAKOUT_SESSIONS = 0"),
 ("settings.py", "NORMAL_VOL_SESSIONS = 50", "NORMAL_VOL_SESSIONS = 20"),
 ("settings.py", "BEFORE_SESSIONS = 20", "BEFORE_SESSIONS = 10"),
 ("settings.py", "RESULT_LAG_QUARTER = 45", "RESULT_LAG_QUARTER = 30"),
 ("settings.py", "RESULT_LAG_YEAR = 60", "RESULT_LAG_YEAR = 45"),
 ("settings.py", 'DRASTIC_EPS = "EPS_BIG_GROWTH"', 'DRASTIC_EPS = "EPS_MIN_GROWTH"'),
 ("settings.py", "BREAKOUT_GAIN = 0.20", "BREAKOUT_GAIN = 0.10"),
 ("settings.py", "BREAKOUT_LOSS = -0.08", "BREAKOUT_LOSS = -0.05"),
 ("settings.py", "MA_SESSIONS = 150", "MA_SESSIONS = 50"),
 ("settings.py", "SLOPE_SESSIONS = 25", "SLOPE_SESSIONS = 5"),
 ("settings.py", "SMALL_SAMPLE = 20", "SMALL_SAMPLE = 0"),
 # ---- when a result could be traded on, and the price's move on it
 ("results.py", "if days[i] == day and (not clock or clock >= T.MARKET_CLOSE):", "if days[i] == day and not clock:"),
 ("results.py", "if days[i] == day and (not clock or clock >= T.MARKET_CLOSE):", "if days[i] == day and clock >= T.MARKET_CLOSE:"),
 ("results.py", "    if day < days[0]:\n        return -1, bool(clock)", "    if day < days[0]:\n        return 0, bool(clock)"),
 ("results.py", '"vs_market": None if mk is None else move - mk', '"vs_market": None if mk is None else move'),
 ("results.py", "        return None if mk is None else own - mk", "        return None if mk is None else own"),
 ("results.py", '"gap": float(b.o[i] / prev - 1)', '"gap": float(b.c[i] / prev - 1)'),
 ("results.py", "i = bisect.bisect_right(self.days, day) - 1", "i = bisect.bisect_left(self.days, day)"),
 # ---- the earnings as known on a day
 ("results.py", 'if r.get("announced") and r["announced"][:10] <= as_of}', 'if r.get("announced")}'),
 ("results.py", "        if r.session is None or r.session > day:\n            break", "        if r.session is None:\n            break"),
 ("results.py", "        if r.session is None or r.session > day:\n            break", "        if r.session is None or r.session > day:\n            continue"),
 ("results.py", "cut = c.q.periods.index(qs[k - 1]) + 1 if k > 0 else 0", "cut = c.q.periods.index(qs[k - 1]) + 2 if k > 0 else 0"),
 ("results.py", "    if k >= len(qs):\n        return c\n", "    if True:\n        return c\n"),
 ("results.py", '"drastic": bool((kind == R.GROWTH and g >= big) or kind == R.TURNAROUND)', '"drastic": bool(kind == R.GROWTH and g >= K.EPS_WINNER_GROWTH)'),
 ("results.py", '"decel_two": dec.passed is False', '"decel_two": False'),
 ("results.py", '"decel_one": "one quarter of major deceleration" in dec.measured', '"decel_one": "deceleration" in dec.measured'),
 ("results.py", '"sales_short": bool(R.eps_latest(tc).passed) and not (ks == R.GROWTH and gs >= K.SALES_MIN_GROWTH)', '"sales_short": not (ks == R.GROWTH and gs >= K.SALES_MIN_GROWTH)'),
 ("results.py", '"hold": R.both_accelerating(tc).passed', '"hold": False'),
 ("results.py", "            d = end + dt.timedelta(days=usual if usual is not None else _default_lag(c, p))", "            d = end + dt.timedelta(days=_default_lag(c, p))"),
 # ---- a pattern and the earnings
 ("connect.py", "    ref = bo if bo is not None else end ", "    ref = end "),
 ("connect.py", "    k0, k1 = known(tl, lip), known(tl, ref)", "    k0, k1 = known(tl, lip), len(tl)"),
 ("connect.py", "inside = [r for r in tl if r.session is not None and lip < r.session <= end]", "inside = [r for r in tl if r.session is not None and lip < r.session]"),
 ("connect.py", '"on_results": bool(bo is not None and since is not None and since <= T.ON_RESULTS_SESSIONS)', '"on_results": bool(since is not None and since <= T.ON_RESULTS_SESSIONS)'),
 ("connect.py", "nxt = next((r for r in tl[k1:] if r.session is not None and r.session > ref), None) if bo is not None else None", "nxt = next((r for r in tl[k1 - 1:] if r.session is not None), None) if bo is not None else None"),
 ("connect.py", '"estimated": bool((last is not None and last.how == ESTIMATED) or any(r.how == ESTIMATED for r in inside))', '"estimated": False'),
 ("connect.py", '"loose_to_tight": bool(drastic and tight)', '"loose_to_tight": bool(drastic)'),
 ("connect.py", 'if any(p["stage"] == "forming" or p["outcome"]["sessions_since"] <= recent for p in q):', 'if any(p["stage"] == "forming" or p["outcome"]["sessions_since"] < recent for p in q):'),
 ("connect.py", 'if any(len(p["failed_core"]) == 1 for p in patterns):', 'if any(len(p["failed_core"]) <= 2 for p in patterns):'),
 ("connect.py", '    if len(r["failed_core"]) == 1:\n        return "one_short"', '    if len(r["failed_core"]) <= 2:\n        return "one_short"'),
 ("connect.py", "    if b.c[n] > now and now > then:", "    if now > then:"),
 ("connect.py", "    if b.c[n] < now and now < then:", "    if now < then:"),
 ("connect.py", 'return "both" if trend == "uptrend" else "earnings_ahead"', 'return "both"'),
 ("connect.py", 'return "price_ahead" if trend == "uptrend" else "neither"', 'return "neither"'),
 ("connect.py", "    if g >= K.EPS_WINNER_GROWTH:", "    if g > K.EPS_WINNER_GROWTH:"),
 ("connect.py", "    if g >= K.EPS_BIG_GROWTH:", "    if g > K.EPS_BIG_GROWTH:"),
 ("connect.py", "    if g >= K.EPS_MIN_GROWTH:", "    if g > K.EPS_MIN_GROWTH:"),
 ("connect.py", '    if earnings.get("hold"):\n        return "hold"', '    if False:\n        return "hold"'),
 ("connect.py", '    if not e or not e["sell"]:\n        return None', '    if not e:\n        return None'),
 # ---- the studies
 ("studies.py", 'return min(ps, key=lambda p: (not p["qualifies"], len(p["failed_core"])))', "return ps[0]"),
 ("studies.py", '["sessions_since"] > T.SAME_BREAKOUT_SESSIONS:', '["sessions_since"] >= T.SAME_BREAKOUT_SESSIONS:'),
 ("studies.py", 'if group and group[0]["outcome"]["sessions_since"]', 'if group and group[-1]["outcome"]["sessions_since"]'),
 ("studies.py", 'p["link"]["estimated"] is estimated and', "True and"),
 ("studies.py", '[x["best_close_vs_pivot"] >= T.BREAKOUT_GAIN for x in o]', '[x["best_close_vs_pivot"] > T.BREAKOUT_GAIN for x in o]'),
 ("studies.py", '[x["worst_close_vs_pivot"] <= T.BREAKOUT_LOSS for x in o]', '[x["worst_close_vs_pivot"] < T.BREAKOUT_LOSS for x in o]'),
 ("studies.py", 'n["eps_growth"] >= EG.K.EPS_MIN_GROWTH) or n["eps_kind"] == EG.R.TURNAROUND', 'n["eps_growth"] > EG.K.EPS_MIN_GROWTH)'),
 ("studies.py", 'ps = [p for r in recs for p in events(r) if p["link"]["drastic"] is not None]', 'ps = [p for r in recs for p in r["patterns"] if p["link"]["drastic"] is not None]'),
 ("studies.py", '"chance": near / sessions if sessions else None', '"chance": len(on) / sessions if sessions else None'),
 ("studies.py", 'return "under 5 years" if y < 5 else', 'return "under 5 years" if y < 3 else'),
 ("studies.py", 'rs = [x for r in recs for x in r["results"] if x["reaction"] and x["eps_kind"]]', 'rs = [x for r in recs for x in r["results"] if x["eps_kind"]]'),
 # ---- the run
 ("analyse.py", '    q = [p for p in r["patterns"] if p["qualifies"]]\n    if q:\n        return _newest(q)', '    q = []\n    if q:\n        return _newest(q)'),
 ("analyse.py", '    one = [p for p in r["patterns"] if len(p["failed_core"]) == 1]', '    one = [p for p in r["patterns"] if len(p["failed_core"]) <= 3]'),
 ("analyse.py", 'judged = [p for p in pats if p.stage in ("breakout", "forming")]', "judged = list(pats)"),
 ("analyse.py", "main = min(judged, key=lambda p: CP.S.priority(b, p)) if judged else None", "main = judged[0] if judged else None"),
 # ---- the evaluation
 ("verify.py", "    if day in days and clock and clock < T.MARKET_CLOSE:\n        return day", "    if day in days and clock:\n        return day"),
 ("verify.py", '            if p["link"]["known_at_end"] != len(run):', "            if False:"),
 ("verify.py", "                if d is None or d <= ref:", "                if False:"),
 ("verify.py", "        if diffs:\n            bad.append(f\"{s}: differs in {', '.join(diffs)}\")", "        if False:\n            pass"),
 ("verify.py", '            if abs(move - k["move"]) > TOL or abs((move - mk) - k["vs_market"]) > TOL:', "            if False:"),
 ("verify.py", '                if k["after_20"] is None or abs(after - k["after_20"]) > TOL:', "                if False:"),
 ("verify.py", '            if day != k["date"]:', "            if False:"),
 ("verify.py", "            if not 0 < (day - end).days <= LATE_DAYS:", "            if False:"),
 # ---- when results were announced (fetch_result_dates.py)
 ("fetch_result_dates.py", "        if both:                                          # a", "        if False:"),
 ("fetch_result_dates.py", 'd = filed[-1] if len(filed) > 1 and POSTPONED.search(days[filed[-1]]["text"]) else filed[0]', "d = filed[0]"),
 ("fetch_result_dates.py", 'd = filed[-1] if len(filed) > 1 and POSTPONED.search(days[filed[-1]]["text"]) else filed[0]', "d = filed[-1]"),
 ("fetch_result_dates.py", 'pick = (named[0]["at"], HOW_FILING, named[0])', 'pick = (named[-1]["at"], HOW_FILING, named[-1])'),
 ("fetch_result_dates.py", "return max(named, key=period_end) if named else None", "return named[0] if named else None"),
 ("fetch_result_dates.py", '(SUBMITTED.search(f["text"]) or not NOT_RESULTS.search(f["category"] + " " + f["text"]))', "True"),
 ("fetch_result_dates.py", "LATE_DAYS = 120 ", "LATE_DAYS = 200 "),
 ("fetch_result_dates.py", "QUARTER_DAYS = 92", "QUARTER_DAYS = 200"),
 ("fetch_result_dates.py", "lo, hi = (end + dt.timedelta(days=1)).isoformat()", "lo, hi = (end - dt.timedelta(days=30)).isoformat()"),
 ("fetch_result_dates.py", "            if (says and says != q) or", "            if False or"),
 ("fetch_result_dates.py", "first = min([f for f in named if f[\"at\"][:10] == d] + ([outcome[d]] if outcome[d] else []), key=lambda f: f[\"at\"])", "first = min([f for f in named if f[\"at\"][:10] == d], key=lambda f: f[\"at\"])"),
]
killed, survived, missing = 0, [], []
for i, (name, old, new) in enumerate(MUTS, 1):
    fresh()
    p = M / name
    src = p.read_text()
    if src.count(old) != 1:
        missing.append((name, old[:70], src.count(old)))
        continue
    p.write_text(src.replace(old, new))
    failed, line = run()
    if failed or "error" in line.lower():
        killed += 1
    else:
        survived.append((name, old[:90], new[:60]))
        print(f"  SURVIVED {name}: {old[:90]!r} -> {new[:60]!r}   [{line}]")
print(f"{len(MUTS)} mutations: {killed} caught, {len(survived)} survived, {len(missing)} not applied")
for m in missing:
    print("  NOT APPLIED (the text is not there exactly once):", m)
sys.exit(1 if survived or missing else 0)
