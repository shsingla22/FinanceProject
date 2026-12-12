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
 ("rows.py", '    q = [p for p in r["patterns"] if p["qualifies"]]\n    if q:\n        return _newest(q)', '    q = []\n    if q:\n        return _newest(q)'),
 ("rows.py", '    one = [p for p in r["patterns"] if len(p["failed_core"]) == 1]', '    one = [p for p in r["patterns"] if len(p["failed_core"]) <= 3]'),
 ("analyse.py", 'judged = [p for p in pats if p.stage in ("breakout", "forming")]', "judged = list(pats)"),
 ("analyse.py", "main = min(judged, key=lambda p: CP.S.priority(b, p)) if judged else None", "main = judged[0] if judged else None"),
 # ---- the two closer looks: the stocks breaking out and their earnings; the earnings qualifiers and their charts
 ("settings.py", "VOLUME_RECENT = 10", "VOLUME_RECENT = 20"),
 ("settings.py", "VOLUME_BEFORE = 50", "VOLUME_BEFORE = 30"),
 ("settings.py", "VOLUME_WEEKS = 13", "VOLUME_WEEKS = 16"),
 ("settings.py", "VOLUME_RISING = 1.25", "VOLUME_RISING = 1.5"),
 ("settings.py", "BREAKING_OUT_SESSIONS = 5", "BREAKING_OUT_SESSIONS = 10"),
 ("connect.py", "int(round(normal * (1 + K.BREAKOUT_VOL_MIN)))", "int(round(normal * (1 + K.BREAKOUT_VOL_MAJOR)))"),
 ("connect.py", "normal = b.avg_volume(n + 1, K.NORMAL_VOL_SESSIONS)", "normal = b.avg_volume(n, K.NORMAL_VOL_SESSIONS)"),
 ("connect.py", "before = b.avg_volume(n + 1 - r, w)", "before = b.avg_volume(n + 1, w)"),
 ("connect.py", "up = float(b.v[a:n + 1][b.c[a:n + 1] > b.c[a - 1:n]].sum())", "up = float(b.v[a:n + 1][b.c[a:n + 1] >= b.c[a - 1:n]].sum())"),
 ("connect.py", "down = float(b.v[a:n + 1][b.c[a:n + 1] < b.c[a - 1:n]].sum())", "down = float(b.v[a:n + 1].sum())"),
 ("connect.py", "if avg and b.w_v[k] >= K.ACCUM_VOL * avg:", "if avg and b.w_v[k] >= K.HEAVY_SELL_VOL * avg:"),
 ("connect.py", "(acc if b.w_c[k] > b.w_c[k - 1] else dist).append(b.w_dates[k])", "(acc if b.w_c[k] < b.w_c[k - 1] else dist).append(b.w_dates[k])"),
 ("focus.py", 'p["outcome"]["sessions_since"] <= CP.K.RECENT_BREAKOUT_SESSIONS]\n    return min(month', 'p["outcome"]["sessions_since"] < CP.K.RECENT_BREAKOUT_SESSIONS]\n    return min(month'),
 ("focus.py", 'return min(month, key=lambda p: (not p["qualifies"], len(p["failed_core"]), p["outcome"]["sessions_since"])) if month else None', 'return min(month, key=lambda p: p["outcome"]["sessions_since"]) if month else None'),
 ("focus.py", 'return min(month, key=lambda p: (not p["qualifies"], len(p["failed_core"]), p["outcome"]["sessions_since"])) if month else None', 'return min(month, key=lambda p: (not p["qualifies"], len(p["failed_core"]))) if month else None'),
 ("focus.py", 'return p["stage"] == "breakout" and p["outcome"]["sessions_since"] <= T.BREAKING_OUT_SESSIONS', 'return p["stage"] == "breakout" and p["outcome"]["sessions_since"] < T.BREAKING_OUT_SESSIONS'),
 ("focus.py", 'return min(len(p["failed_core"]), 3)', 'return min(len(p["failed_core"]), 2)'),
 ("focus.py", "return sorted(out, key=lambda x: (x[1][\"outcome\"][\"sessions_since\"], x[0][\"symbol\"]))", "return sorted(out, key=lambda x: x[0][\"symbol\"])"),
 ("focus.py", '        if bo is not None and is_now(bo):\n            return (0,', '        if bo is not None and is_now(bo):\n            return (2,'),
 ("focus.py", '            return (1, f.get("to_pivot") if f.get("to_pivot") is not None else 9, r["symbol"])', '            return (1, 0, r["symbol"])'),
 ("focus.py", '        return (3, r["snapshot"]["below_high"] if r["snapshot"] else 9, r["symbol"])', '        return (3, 0, r["symbol"])'),
 ("focus.py", 'return sorted([r for r in recs if r["earnings_state"] == state], key=key)', "return sorted(recs, key=key)"),
 ("focus.py", 'return "one core rule short" if n == 1 else f"fail {n} core rules"', 'return "one core rule short" if n <= 2 else f"fail {n} core rules"'),
 ("focus.py", '    for k in e["failed_core"]:\n        c = check(cks, k)', '    for k in e["failed_core"][:1]:\n        c = check(cks, k)'),
 ("focus.py", 'tag = ("sales and earnings growth both accelerating for 3 quarters" if e["hold"] else', 'tag = ("sales and earnings growth both accelerating for 3 quarters" if False else'),
 ("focus.py", '"one quarter of major deceleration" if e["one_quarter_decel"] else', '"one quarter of major deceleration" if False else'),
 ("focus.py", '    if e["eps_cagr"] is not None:\n        return f"EPS', '    if True:\n        return f"EPS'),
 ("focus.py", '    near = [x for x in bo if len(x[1]["failed_core"]) <= 1]', '    near = [x for x in bo if len(x[1]["failed_core"]) <= 0]'),
 ("focus.py", 'x[0]["earnings_state"] in ("qualifies", "one_short")]\n    order', 'x[0]["earnings_state"] in ("qualifies", "one_short", "weak")]\n    order'),
 ("focus.py", "    judged_b = [r for r, _ in bo if r[\"earnings\"][\"latest\"]]", "    judged_b = [r for r in recs if r[\"earnings\"][\"latest\"]]"),
 ("focus.py", '(" — **on the results**" if L["on_results"] else "")', '(" — **on the results**" if True else "")'),
 ("focus.py", '(" (the results date is an estimate)" if L["estimated"] else ""))', '"")'),
 ("focus.py", '("volume is rising" if rv >= T.VOLUME_RISING else "volume is drying up" if rv <= CP.K.DRYUP_RATIO else "about the same")', '("volume is rising" if rv > T.VOLUME_RISING else "volume is drying up" if rv <= CP.K.DRYUP_RATIO else "about the same")'),
 ("focus.py", '("volume is rising" if rv >= T.VOLUME_RISING else "volume is drying up" if rv <= CP.K.DRYUP_RATIO else "about the same")', '("volume is rising" if rv >= T.VOLUME_RISING else "volume is drying up" if rv < CP.K.DRYUP_RATIO else "about the same")'),
 ("focus.py", '" (more on the way down)" if ud <= 1 / T.VOLUME_RISING else "")', '" (more on the way down)" if ud <= 1 else "")'),
 ("focus.py", '("accumulation" if len(a) > len(d) else "distribution" if len(d) > len(a) else', '("accumulation" if len(a) >= len(d) else "distribution" if len(d) > len(a) else'),
 ("focus.py", "for c in [check(f[\"checks\"], key)] if c and c[\"result\"] != \"n/a\"]", "for c in [check(f[\"checks\"], key)] if c]"),
 ("focus.py", '(f" (within {CP.K.NEAR_PIVOT:.0%} of the pivot)" if tp <= CP.K.NEAR_PIVOT else "")', '(f" (within {CP.K.NEAR_PIVOT:.0%} of the pivot)" if tp < CP.K.NEAR_PIVOT else "")'),
 ("focus.py", "so a breakout on that volume would qualify.\" if not f[\"failed_core\"] else", "so a breakout on that volume would qualify.\" if True else"),
 ("focus.py", "shares(v['normal'] * (1 + CP.K.BREAKOUT_VOL_MAJOR))", "shares(v['normal'] * CP.K.BREAKOUT_VOL_MAJOR)"),
 ("focus.py", "    bo = recent_breakout(r)\n    if bo is not None:\n        o = bo[\"outcome\"]", "    bo = (year_breakouts(r) or [None])[0]\n    if bo is not None:\n        o = bo[\"outcome\"]"),
 ("focus.py", '    up = snap["high_52w"] / snap["close"] - 1', '    up = snap["below_high"]'),
 ("analyse.py", '"volume": volume,', '"volume": None,'),
 ("verify.py", "    if set(got) != want or len(got) != len(want):", "    if False:"),
 ("verify.py", "            if set(xs) != who or len(xs) != len(who):", "            if False:"),
 ("verify.py", '                if not v or abs(v["normal"] - normal) > 1 or abs(v["breakout_needs"] - normal * more) > 1:', "                if False:"),
 # ---- the document's newer passages: the kinds of stock, the market's cycle, the P/E
 ("results.py", "    if k <= 0 or c.late_action:\n        return None\n    tc = as_known(c, k)", "    if k <= 0:\n        return None\n    tc = as_known(c, k)"),
 ("results.py", "    tc = as_known(c, k)\n    qs = tc.quarters\n    e = EG.R.eps_4q(tc, qs[-1])[0] if qs else None", "    tc = c\n    qs = tc.quarters\n    e = EG.R.eps_4q(tc, qs[-1])[0] if qs else None"),
 ("results.py", "    e = EG.R.eps_4q(tc, qs[-1])[0] if qs else None", "    e = EG.R.eps_4q(tc, qs[-1])[1] if qs else None"),
 ("results.py", "    return float(close / e) if e is not None and e > 0 else None", "    return float(close / e) if e is not None else None"),
 ("connect.py", "    if not fall or b.dates[0] > fall[\"low\"]:", "    if not fall:"),
 ("connect.py", "    i = next(i for i, d in enumerate(b.dates) if d >= fall[\"low\"])", "    i = next(i for i, d in enumerate(b.dates) if d > fall[\"low\"])"),
 ("connect.py", "    return float(b.c[-1] / b.c[i] - 1) if b.c[i] else None", "    return float(b.c[i] / b.c[-1] - 1) if b.c[i] else None"),
 ("studies.py", "    won = [(r, p) for r, p in bs if p[\"outcome\"][\"best_close_vs_pivot\"] >= T.BREAKOUT_GAIN]", "    won = [(r, p) for r, p in bs if p[\"outcome\"][\"best_close_vs_pivot\"] > T.BREAKOUT_GAIN]"),
 ("studies.py", "\"of_breakouts\": {k: share([r[\"earnings\"][\"kind\"] == k for r, _ in bs]) for k, _ in KINDS}}", "\"of_breakouts\": {k: share([r[\"earnings\"][\"kind\"] == k for r, _ in won]) for k, _ in KINDS}}"),
 ("studies.py", "    bs = breakouts(recs)\n    won = [", "    bs = breakouts(recs, estimated=True) + breakouts(recs)\n    won = ["),
 ("studies.py", "        have = [r for r in xs if r.get(\"since_market_low\") is not None]\n        return {\"label\": label, \"n\": len(xs), \"priced\": len(have), \"since\": med([r[\"since_market_low\"] for r in have]),", "        have = [r for r in xs if r.get(\"since_market_low\") is not None]\n        return {\"label\": label, \"n\": len(xs), \"priced\": len(have), \"since\": med([r[\"since_market_low\"] or 0.0 for r in xs]),"),
 ("studies.py", "[r for r in recs if r[\"earnings\"][\"kind\"] == \"growth\" and r[\"earnings\"][\"young\"]]", "[r for r in recs if r[\"earnings\"][\"young\"]]"),
 ("studies.py", "\"uptrend\": share([r[\"trend\"] == \"uptrend\" for r in xs if r[\"price_history\"]]),", "\"uptrend\": share([r[\"trend\"] != \"downtrend\" for r in xs if r[\"price_history\"]]),"),
 ("studies.py", "        if p[\"outcome\"][\"now_vs_pivot\"] >= T.BREAKOUT_GAIN and p[\"link\"].get(\"pe\") and r[\"earnings\"][\"pe\"] and r[\"symbol\"] not in up:", "        if p[\"outcome\"][\"now_vs_pivot\"] > T.BREAKOUT_GAIN and p[\"link\"].get(\"pe\") and r[\"earnings\"][\"pe\"] and r[\"symbol\"] not in up:"),
 ("studies.py", "        if p[\"outcome\"][\"now_vs_pivot\"] >= T.BREAKOUT_GAIN and p[\"link\"].get(\"pe\") and r[\"earnings\"][\"pe\"] and r[\"symbol\"] not in up:", "        if p[\"outcome\"][\"now_vs_pivot\"] >= T.BREAKOUT_GAIN and p[\"link\"].get(\"pe\") and r[\"earnings\"][\"pe\"]:"),
 ("studies.py", "        if p[\"outcome\"][\"now_vs_pivot\"] >= T.BREAKOUT_GAIN and p[\"link\"].get(\"pe\") and r[\"earnings\"][\"pe\"] and r[\"symbol\"] not in up:", "        if p[\"link\"].get(\"pe\") and r[\"earnings\"][\"pe\"] and r[\"symbol\"] not in up:"),
 ("studies.py", "\"expanded\": share([r[\"earnings\"][\"pe\"] > p[\"link\"][\"pe\"] for r, p in grew])}", "\"expanded\": share([r[\"earnings\"][\"pe\"] < p[\"link\"][\"pe\"] for r, p in grew])}"),
 ("studies.py", "\"now\": med([r[\"earnings\"][\"pe\"] for r, _ in grew]),", "\"now\": med([p[\"link\"][\"pe\"] for r, p in grew]),"),
 ("cycles.py", "    return r[\"trend\"] == \"uptrend\" or any(p[\"stage\"] == \"breakout\" and p[\"outcome\"][\"now_vs_pivot\"] > 0 for p in r[\"patterns\"])", "    return r[\"trend\"] == \"uptrend\""),
 ("cycles.py", "    return r[\"trend\"] == \"uptrend\" or any(p[\"stage\"] == \"breakout\" and p[\"outcome\"][\"now_vs_pivot\"] > 0 for p in r[\"patterns\"])", "    return r[\"trend\"] == \"uptrend\" or any(p[\"stage\"] == \"breakout\" and p[\"outcome\"][\"now_vs_pivot\"] >= 0 for p in r[\"patterns\"])"),
 ("cycles.py", "    slow = sorted([r for r in recs if r[\"earnings\"][\"cyclical_slowdown\"] and r[\"price_history\"] and rally(r)],", "    slow = sorted([r for r in recs if r[\"earnings\"][\"cyclical\"] and r[\"price_history\"] and rally(r)],"),
 ("cycles.py", "                  key=lambda r: r[\"snapshot\"][\"below_high\"])\n    A += [\"\", f\"**Cyclicals in a rally", "                  key=lambda r: r[\"symbol\"])\n    A += [\"\", f\"**Cyclicals in a rally"),
 ("cycles.py", "r[\"earnings\"][\"kind\"] == \"growth\" and r[\"earnings\"][\"young\"] and r[\"chart_state\"] in QUAL + (\"one_short\",)]", "r[\"earnings\"][\"young\"] and r[\"chart_state\"] in QUAL + (\"one_short\",)]"),
 ("cycles.py", "r[\"earnings\"][\"kind\"] == \"growth\" and r[\"earnings\"][\"young\"] and r[\"chart_state\"] in QUAL + (\"one_short\",)]", "r[\"earnings\"][\"kind\"] == \"growth\" and r[\"earnings\"][\"young\"] and r[\"chart_state\"] in QUAL]"),
 ("cycles.py", "r[\"earnings\"][\"kind\"] == \"growth\" and r[\"earnings\"][\"young\"] and r[\"chart_state\"] in QUAL + (\"one_short\",)]", "r[\"earnings\"][\"kind\"] == \"growth\" and r[\"chart_state\"] in QUAL + (\"one_short\",)]"),
 ("cycles.py", "\"growth stocks have led, as the document says of the initial phase of a bull market.\" if g[\"since\"] > c[\"since\"] + 0.005 else", "\"growth stocks have led, as the document says of the initial phase of a bull market.\" if True else"),
 ("cycles.py", "    comp = [r for r in recs if r[\"earnings\"][\"profits_rising\"] and r[\"earnings\"][\"_strong\"] and r[\"earnings\"][\"pe\"] is not None", "    comp = [r for r in recs if r[\"earnings\"][\"_strong\"] and r[\"earnings\"][\"pe\"] is not None"),
 ("cycles.py", "    comp = [r for r in recs if r[\"earnings\"][\"profits_rising\"] and r[\"earnings\"][\"_strong\"] and r[\"earnings\"][\"pe\"] is not None", "    comp = [r for r in recs if r[\"earnings\"][\"profits_rising\"] and r[\"earnings\"][\"pe\"] is not None"),
 ("cycles.py", "r[\"earnings\"][\"pe\"] < r[\"earnings\"][\"pe_year_ago\"] and r[\"price_history\"]]", "r[\"price_history\"]]"),
 ("cycles.py", "    comp.sort(key=lambda r: (len(r[\"earnings\"][\"failed_core\"]), r[\"earnings\"][\"pe\"] / r[\"earnings\"][\"pe_year_ago\"]))", "    comp.sort(key=lambda r: r[\"earnings\"][\"pe\"] / r[\"earnings\"][\"pe_year_ago\"])"),
 ("cycles.py", "    held = sum(1 for r in comp if r[\"trend\"] != \"uptrend\")", "    held = sum(1 for r in comp if r[\"trend\"] == \"downtrend\")"),
 ("cycles.py", "    just = [r for r in qs if r[\"earnings\"][\"pe_low_justified\"]]", "    just = [r for r in recs if r[\"earnings\"][\"pe_low_justified\"]]"),
 ("cycles.py", "    lowest = [r for r in qs if r[\"earnings\"][\"pe_lowest_in_group\"]]", "    lowest = [r for r in qs if r[\"earnings\"][\"pe_low_justified\"]]"),
 ("focus.py", "(f\" — **with the first hint of an earnings slowdown**: {e['slowdown_hint']}\" if e[\"cyclical_slowdown\"] else", "(f\" — **with the first hint of an earnings slowdown**: {e['slowdown_hint']}\" if False else"),
 ("focus.py", "        if e[\"pe_lowest_in_group\"]:\n            p +=", "        if False:\n            p +="),
 ("focus.py", "        if e[\"pe_low_justified\"]:\n            p +=", "        if False:\n            p +="),
 ("focus.py", "\"growth\": \"a growth stock\" + (f\", young (listed {e['listed']})\" if e[\"young\"] else \"\"),", "\"growth\": \"a growth stock\","),
 ("analyse.py", "float(b.c[p.breakout if p.breakout is not None else p.end]))", "float(b.c[-1]))"),
 ("analyse.py", "RS.pe_known(c, d[\"link\"][\"known_at_end\"],", "RS.pe_known(c, len(tl),"),
 ("verify.py", "                if (mine is None) != (theirs is None) or (mine is not None and abs(mine / theirs - 1) > PE_TOL):", "                if False:"),
 ("verify.py", "            if (mine is None) != (theirs is None) or (mine is not None and abs(mine - theirs) > 1e-9):", "            if False:"),
 ("verify.py", "        if x[\"session\"] is None or (x[\"session\"] >= 0 and b.dates[x[\"session\"]] > day):\n            break", "        if x[\"session\"] is None:\n            break"),
 # ---- ratings
 ("settings.py", 'GRADES = ((85, "A+"), (75, "A"),', 'GRADES = ((80, "A+"), (75, "A"),'),
 ("settings.py", '(65, "B+"), (55, "B"), (40, "C"), (25, "D"), (0, "E"))', '(65, "B+"), (55, "B"), (45, "C"), (25, "D"), (0, "E"))'),
 ("settings.py", '("growth", "Latest quarter\'s growth", 30), ("quality", "Quality of the earnings", 15)', '("growth", "Latest quarter\'s growth", 20), ("quality", "Quality of the earnings", 25)'),
 ("settings.py", "RATE_EPS = ((0.0, 0), (0.25, 60), (0.40, 80), (0.70, 100))", "RATE_EPS = ((0.0, 0), (0.25, 50), (0.40, 80), (0.70, 100))"),
 ("settings.py", "RATE_EPS = ((0.0, 0), (0.25, 60), (0.40, 80), (0.70, 100))", "RATE_EPS = ((0.0, 0), (0.25, 60), (0.40, 80), (1.00, 100))"),
 ("settings.py", "RATE_SALES = ((0.0, 0), (0.20, 70), (0.40, 100))", "RATE_SALES = ((0.0, 0), (0.20, 60), (0.40, 100))"),
 ("settings.py", "RATE_TURNAROUND = 80", "RATE_TURNAROUND = 60"),
 ("settings.py", "RATE_OPERATING = ((-0.20, 0), (0.0, 60), (0.25, 100))", "RATE_OPERATING = ((-0.20, 0), (0.0, 50), (0.25, 100))"),
 ("settings.py", "RATE_MARGIN = ((-0.05, 0), (-0.01, 60), (0.0, 75), (0.03, 100))", "RATE_MARGIN = ((-0.05, 0), (-0.01, 60), (0.0, 65), (0.03, 100))"),
 ("settings.py", "RATE_MARGIN = ((-0.05, 0), (-0.01, 60), (0.0, 75), (0.03, 100))", "RATE_MARGIN = ((-0.10, 0), (-0.01, 60), (0.0, 75), (0.03, 100))"),
 ("settings.py", "RATE_PAT_SALES = ((-0.20, 0), (0.0, 70), (0.20, 100))", "RATE_PAT_SALES = ((-0.20, 0), (0.0, 60), (0.20, 100))"),
 ("settings.py", "RATE_PAT_TURNAROUND = 85", "RATE_PAT_TURNAROUND = 70"),
 ("settings.py", "RATE_DILUTION = ((0.05, 60), (0.25, 0))", "RATE_DILUTION = ((0.05, 60), (0.45, 0))"),
 ("settings.py", '"none": 65, "accelerating": 85, "hold": 100}', '"none": 60, "accelerating": 85, "hold": 100}'),
 ("settings.py", '"none": 65, "accelerating": 85, "hold": 100}', '"none": 65, "accelerating": 80, "hold": 100}'),
 ("settings.py", 'RATE_TREND = {"two": 0, "one": 35,', 'RATE_TREND = {"two": 0, "one": 45,'),
 ("settings.py", "RATE_YEARS_UP = (0, 25, 55, 100)", "RATE_YEARS_UP = (0, 33, 67, 100)"),
 ("settings.py", "RATE_ANNUAL = ((0.0, 0), (0.25, 65), (0.36, 85), (0.50, 100))", "RATE_ANNUAL = ((0.0, 0), (0.25, 65), (0.40, 85), (0.50, 100))"),
 ("settings.py", "RATE_ANNUAL = ((0.0, 0), (0.25, 65), (0.36, 85), (0.50, 100))", "RATE_ANNUAL = ((0.0, 0), (0.25, 55), (0.36, 85), (0.50, 100))"),
 ("settings.py", "RATE_ANNUAL_TURNAROUND = 75", "RATE_ANNUAL_TURNAROUND = 60"),
 ("settings.py", "RATE_SLOWING = ((0.0, 0), (0.25, 60))", "RATE_SLOWING = ((0.0, 0), (0.25, 80))"),
 ("settings.py", "RATE_STABILITY = ((0.10, 100), (0.40, 0))", "RATE_STABILITY = ((0.10, 100), (0.30, 0))"),
 ("settings.py", "RATE_ROE = ((0.0, 0), (0.17, 65), (0.25, 85), (0.50, 100))", "RATE_ROE = ((0.0, 0), (0.17, 55), (0.25, 85), (0.50, 100))"),
 ("settings.py", "RATE_ROE = ((0.0, 0), (0.17, 65), (0.25, 85), (0.50, 100))", "RATE_ROE = ((0.0, 0), (0.17, 65), (0.25, 80), (0.50, 100))"),
 ("settings.py", "RATE_GROUP = ((0, 0), (1, 75), (3, 100))", "RATE_GROUP = ((0, 0), (1, 60), (3, 100))"),
 ("settings.py", "RATE_STALE = 0.5", "RATE_STALE = 1.0"),
 ("settings.py", '("pattern", "Pattern", 35), ("trend", "Price trend", 20), ("rs", "Relative strength", 25)', '("pattern", "Pattern", 25), ("trend", "Price trend", 20), ("rs", "Relative strength", 35)'),
 ("settings.py", "RATE_PATTERN_POWER = 2", "RATE_PATTERN_POWER = 1"),
 ("settings.py", "RATE_FAILED_BREAKOUT = ((-0.08, 0.4), (0.0, 1.0))", "RATE_FAILED_BREAKOUT = ((-0.08, 0.2), (0.0, 1.0))"),
 ("settings.py", "RATE_FAILED_BREAKOUT = ((-0.08, 0.4), (0.0, 1.0))", "RATE_FAILED_BREAKOUT = ((-0.16, 0.4), (0.0, 1.0))"),
 ("settings.py", 'RATE_TREND_PRICE = {"uptrend": 70, "sideways": 40, "downtrend": 10}', 'RATE_TREND_PRICE = {"uptrend": 70, "sideways": 30, "downtrend": 10}'),
 ("settings.py", "RATE_NEAR_HIGH = ((0.0, 30), (0.25, 0))", "RATE_NEAR_HIGH = ((0.0, 30), (0.50, 0))"),
 ("settings.py", "RATE_RS_CHANGE = ((-0.25, 0), (0.0, 50), (0.25, 100))", "RATE_RS_CHANGE = ((-0.50, 0), (0.0, 50), (0.25, 100))"),
 ("settings.py", "RATE_RS_HIGH = ((0.02, 100), (0.25, 0))", "RATE_RS_HIGH = ((0.02, 100), (0.50, 0))"),
 ("settings.py", '"volume about the same as before": 50, "rising on lighter volume": 40,', '"volume about the same as before": 50, "rising on lighter volume": 60,'),
 ("settings.py", "RATE_UP_DOWN = ((0.5, 0), (1.0, 50), (2.0, 100))", "RATE_UP_DOWN = ((0.25, 0), (1.0, 50), (2.0, 100))"),
 ("settings.py", "RATE_ACCUMULATION = ((-2, 0), (0, 50), (2, 100))", "RATE_ACCUMULATION = ((-2, 0), (0, 50), (4, 100))"),
 ("rating.py", "    if x <= pts[0][0]:\n        return float(pts[0][1])", "    if x <= pts[0][0]:\n        return 0.0 * x + float(pts[1][1])"),
 ("rating.py", "    return float(pts[-1][1])", "    return float(pts[-1][1]) * x / pts[-1][0]"),
 ("rating.py", "    return next(g for floor, g in T.GRADES if score >= floor)", "    return next(g for floor, g in T.GRADES if score > floor or floor == 0)"),
 ("rating.py", "    have = [(w, s) for w, s in items if s is not None]", "    have = [(w, s or 0.0) for w, s in items]"),
 ("rating.py", "    if stale and score is not None:\n        score *= T.RATE_STALE", "    if False:\n        score *= T.RATE_STALE"),
 ("rating.py", '"two" if res("decelerating") == "FAIL" else "one" if e["one_quarter_decel"] else\n             "hold" if e["hold"] else', '"two" if res("decelerating") == "FAIL" else "hold" if e["hold"] else "one" if e["one_quarter_decel"] else\n             "hold" if e["hold"] else'),
 ("rating.py", '"hold" if e["hold"] else "accelerating" if e["accelerating"] else "none")', '"accelerating" if e["accelerating"] else "hold" if e["hold"] else "none")'),
 ("rating.py", "        if res(k) == \"n/a\":\n            return None\n        if val(k) is None:", "        if val(k) is None and res(k) == \"n/a\":\n            return 50.0\n        if val(k) is None:"),
 ("rating.py", "            return float(no_rate_pass) if res(k) == \"pass\" else 0.0", "            return float(no_rate_pass)"),
 ("rating.py", "float(T.RATE_YEARS_UP[years_up]) if years_up is not None else 0.0", "float(T.RATE_YEARS_UP[years_up]) if years_up is not None else None"),
 ("rating.py", "(float(T.RATE_ANNUAL_TURNAROUND) if res(\"annual_growth\") == \"pass\" else 0.0)", "float(T.RATE_ANNUAL_TURNAROUND)"),
 ("rating.py", "scale(e[\"roe\"], T.RATE_ROE) if e[\"roe\"] is not None else 0.0", "scale(e[\"roe\"], T.RATE_ROE) if e[\"roe\"] is not None else None"),
 ("rating.py", "        core = [c for c in p[\"checks\"] if c[\"core\"] and c[\"result\"] != \"n/a\"]", "        core = [c for c in p[\"checks\"] if c[\"core\"]]"),
 ("rating.py", "        core = [c for c in p[\"checks\"] if c[\"core\"] and c[\"result\"] != \"n/a\"]", "        core = [c for c in p[\"checks\"] if c[\"result\"] != \"n/a\"]"),
 ("rating.py", "            keep = scale(now, T.RATE_FAILED_BREAKOUT)", "            keep = 1.0"),
 ("rating.py", "T.RATE_TREND_PRICE[t] + scale(snap[\"below_high\"], T.RATE_NEAR_HIGH)", "T.RATE_TREND_PRICE[t]"),
 ("rating.py", "    net = None if not v else len(v[\"up_weeks\"]) - len(v[\"down_weeks\"])", "    net = None if not v else len(v[\"up_weeks\"])"),
 ("rating.py", "    score = (e[\"score\"] + c[\"score\"]) / 2 if e and c", "    score = max(e[\"score\"], c[\"score\"]) if e and c"),
 ("rating.py", "    if not rec[\"price_history\"]:\n        return None\n    snap, p", "    if False:\n        return None\n    snap, p"),
 ("analyse.py", "    rec[\"rating\"] = RT.rate(rec, e, last3, years_up)", "    rec[\"rating\"] = RT.rate(rec, e, last3, None)"),
 ("connect.py", "    return float(1 - rs[-1] / np.nanmax(rs[max(0, len(rs) - 52):]))", "    return float(1 - rs[-1] / np.nanmax(rs))"),
 ("connect.py", "    return float(1 - rs[-1] / np.nanmax(rs[max(0, len(rs) - 52):]))", "    return float(1 - rs[-1] / np.nanmax(rs[max(0, len(rs) - 26):]))"),
 ("verify.py", "            if not _close(mine, p[\"score\"]):\n                out.append(f\"{k} · {p['name']}: {p['score']} against {mine} from its measures\")", "            if False:\n                pass"),
 ("verify.py", "        if not _close(mine, part[\"score\"]):\n            out.append(f\"{k}: {part['score']} against {mine} from its parts\")", "        if False:\n            pass"),
 ("verify.py", "        if part[\"score\"] is not None and part[\"grade\"] != _grade(part[\"score\"]):", "        if False:"),
 ("verify.py", "    if not _close((e[\"score\"] + c[\"score\"]) / 2 if both else None, o[\"score\"]):", "    if False:"),
 ("verify.py", "not _close(item(e, \"Sales\")[\"score\"], _line(ev[\"sales_growth\"], T.RATE_SALES)):", "False:"),
 ("verify.py", "        if not _close(item(e, \"Return on equity\")[\"score\"], _line(ev[\"roe\"], T.RATE_ROE) if ev[\"roe\"] is not None else 0.0):", "        if False:"),
 ("verify.py", "not _close(item(c, \"The RS line against the Nifty 500\")[\"score\"], _line(r[\"rs_26w\"], T.RATE_RS_CHANGE)):", "False:"),
 ("verify.py", "            if not _close(item(c, \"The last 3 weeks\")[\"score\"], float(want)):", "            if False:"),
 ("verify.py", "        if not row or [int(x) for x in row.groups()] != want:", "        if False:"),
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
