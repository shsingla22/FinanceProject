"""Mutation check of the tests: each setting and each rule's logic is changed in turn, in a fresh copy of the skill's
scripts, and the tests are run; a mutation no test catches has SURVIVED. The unchanged copy must pass first.

  python3 evals/mutate.py [scratch dir]      (default: a temporary directory)
"""
import pathlib, re, shutil, subprocess, sys, tempfile
S = pathlib.Path(__file__).resolve().parents[1] / "scripts"
# (deep enough that data.py, which finds the data four folders up, can import)
M = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(tempfile.mkdtemp()) / "a" / "b" / "c" / "mut"

def fresh():
    if M.exists():
        shutil.rmtree(M)
    shutil.copytree(S, M, ignore=shutil.ignore_patterns("__pycache__"))

def run():
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x", "-p", "no:cacheprovider", "test_skill.py"], cwd=M, capture_output=True, text=True)
    return sorted(set(re.findall(r"FAILED test_skill.py::(\w+)", r.stdout))), (r.stdout.strip().splitlines() or ["(no output)"])[-1]

fresh(); base, line = run()
print("baseline:", line)
if base or not re.fullmatch(r"\d+ passed in .*", line):
    sys.exit(f"the unchanged copy does not pass ({line}): fix that first")
C, R, T, ST, X, SC = "config.py", "rules.py", "text.py", "seats.py", "extract.py", "scan.py"
MUTS = [
 # ---- settings
 (C, "WINDOW_DAYS = 730", "WINDOW_DAYS = 2000"), (C, "WINDOW_DAYS = 730", "WINDOW_DAYS = 300"),
 (C, "TALK_DAYS = 400", "TALK_DAYS = 800"), (C, "TALK_DAYS = 400", "TALK_DAYS = 100"),
 (C, "NEW_WEIGHTS = (0.60, 0.25, 0.15)", "NEW_WEIGHTS = (0.34, 0.33, 0.33)"),
 (C, "RATE_LAUNCHES = ((0, 0), (1, 45), (3, 75), (6, 100))", "RATE_LAUNCHES = ((0, 0), (1, 20), (3, 75), (6, 100))"),
 (C, "RATE_LAUNCHES = ((0, 0), (1, 45), (3, 75), (6, 100))", "RATE_LAUNCHES = ((0, 0), (1, 45), (3, 60), (6, 100))"),
 (C, "RATE_LAUNCHES = ((0, 0), (1, 45), (3, 75), (6, 100))", "RATE_LAUNCHES = ((0, 0), (1, 45), (3, 75), (6, 90))"),
 (C, '"transcript": ((0, 0), (1, 30), (3, 55), (6, 80), (12, 100))', '"transcript": ((0, 0), (1, 10), (3, 55), (6, 80), (12, 100))'),
 (C, '"transcript": ((0, 0), (1, 30), (3, 55), (6, 80), (12, 100))', '"transcript": ((0, 0), (1, 30), (3, 55), (6, 60), (12, 100))'),
 (C, '"transcript": ((0, 0), (1, 30), (3, 55), (6, 80), (12, 100))', '"transcript": ((0, 0), (1, 30), (3, 55), (6, 80), (12, 90))'),
 (C, '"presentation": ((0, 0), (1, 40), (3, 80), (6, 100))', '"presentation": ((0, 0), (1, 40), (3, 55), (6, 100))'),
 (C, '"presentation": ((0, 0), (1, 40), (3, 80), (6, 100))', '"presentation": ((0, 0), (1, 30), (3, 80), (6, 100))'),
 (C, '"report": ((0, 0), (4, 30), (10, 55), (18, 80), (36, 100))', '"report": ((0, 0), (4, 30), (10, 40), (18, 80), (36, 100))'),
 (C, '"report": ((0, 0), (4, 30), (10, 55), (18, 80), (36, 100))', '"report": ((0, 0), (4, 30), (10, 55), (18, 80), (60, 100))'),
 (C, "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 75), (15, 100))", "RATE_CONDITION_REPORT = ((0, 0), (2, 40), (4, 50), (8, 75), (15, 100))"),
 (C, "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 75), (15, 100))", "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 60), (8, 75), (15, 100))"),
 (C, "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 75), (15, 100))", "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 90), (15, 100))"),
 (C, "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 75), (15, 100))", "RATE_CONDITION_REPORT = ((0, 0), (2, 25), (4, 50), (8, 75), (30, 100))"),
 (R, 'return scale(n, K.RATE_CONDITION_REPORT if said_in(co)[0] == "report" else K.RATE_CONDITION)', 'return scale(n, K.RATE_CONDITION)'),
 (R, '    if kind == "report":\n        return int(docs[-1][topic])', '    pass'),
 (R, "        own = level(co, which)", "        own = scale(counts[which], K.RATE_CONDITION)"),
 (C, 'TALK_KINDS = ("transcript", "presentation", "report")', 'TALK_KINDS = ("report", "presentation", "transcript")'),
 (C, "SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.85), (0.40, 1.00))", "SELLS = ((0.0, 0.0), (0.10, 0.50), (0.25, 0.85), (0.40, 1.00))"),
 (C, "SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.85), (0.40, 1.00))", "SELLS = ((0.0, 0.30), (0.10, 0.80), (0.25, 0.85), (0.40, 1.00))"),
 (C, "SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.85), (0.40, 1.00))", "SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.60), (0.40, 1.00))"),
 (C, "SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.85), (0.40, 1.00))", "SELLS = ((0.0, 0.30), (0.10, 0.50), (0.25, 0.85), (0.40, 0.90))"),
 (C, "SELLS_UNKNOWN = 0.50", "SELLS_UNKNOWN = 1.0"),
 (C, "MAMMOTH_RANK = 100", "MAMMOTH_RANK = 500"), (C, "OLDER_YEARS = 15", "OLDER_YEARS = 5"), (C, "MAMMOTH_FACTOR = 0.50", "MAMMOTH_FACTOR = 1.0"),
 (C, '"chief": 100,', '"chief": 80,'), (C, '"chief_unconfirmed": 50,', '"chief_unconfirmed": 100,'), (C, '"owner": 70,', '"owner": 30,'),
 (C, '"chairman": 40,', '"chairman": 10,'), (C, '"cfo": 25}', '"cfo": 60}'),
 (C, "SUCCESSION_DAYS = 365", "SUCCESSION_DAYS = 30"), (C, "SUCCESSION_DAYS = 365", "SUCCESSION_DAYS = 3000"),
 (C, "CONDITION_SENTENCES = 2", "CONDITION_SENTENCES = 1"), (C, "CONDITION_SENTENCES = 2", "CONDITION_SENTENCES = 3"),
 (C, "RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 75), (4, 100))", "RATE_CONDITION = ((0, 0), (1, 40), (2, 50), (3, 75), (4, 100))"),
 (C, "RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 75), (4, 100))", "RATE_CONDITION = ((0, 0), (1, 25), (2, 70), (3, 75), (4, 100))"),
 (C, "RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 75), (4, 100))", "RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 100), (4, 100))"),
 (C, "RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 75), (4, 100))", "RATE_CONDITION = ((0, 0), (1, 25), (2, 50), (3, 75), (4, 90))"),
 (C, "SEVERAL_MDS = 4", "SEVERAL_MDS = 3"), (C, "SEVERAL_MDS = 4", "SEVERAL_MDS = 9"),
 (R, "    if len(people) >= K.SEVERAL_MDS:", "    if len(people) > K.SEVERAL_MDS:"),
 (R, "        if not any(S.same_person(m[\"name\"], p) for p in people):\n            people.append(m[\"name\"])", "        people.append(m[\"name\"])"),
 (R, 'plain = [m for m in ms if m["seat"] == S.CHIEF and plain_md(m)]', 'plain = [m for m in ms if m["seat"] == S.CHIEF]'),
 (R, 'return " ".join(m.get("role", "").lower().split()) in ("managing director", "md")', 'return True'),
 (ST, 'if of_another(after, company) or by_another(flat[max(0, m.start() - 200):m.start("role")], company):', 'if by_another(flat[max(0, m.start() - 200):m.start("role")], company):'),
 (ST, 'if of_another(after, company) or by_another(flat[max(0, m.start() - 200):m.start("role")], company):', 'if of_another(after, company):'),
 (ST, "        return c[0].startswith(w[0]) or w[0].startswith(c[0]) or (len(w[0]) >= 2 and initials.startswith(w[0]))", "        return c[0].startswith(w[0]) or w[0].startswith(c[0])"),
 (ST, "        return c[0].startswith(w[0]) or w[0].startswith(c[0]) or (len(w[0]) >= 2 and initials.startswith(w[0]))", "        return True"),
 (ST, "    return len(w) <= len(c) and all(x == y for x, y in zip(w, c))", "    return all(x == y for x, y in zip(w, c))"),
 (ST, "    return len(w) <= len(c) and all(x == y for x, y in zip(w, c))", "    return w[0] == c[0]"),
 (ST, "(?!directors\\b)", ""),
 (ST, "        return True                                    # nothing to tell them apart by", "        return False"),
 (ST, "            if _ITS.search(before) and _A_PART_OF.search(flat[max(0, m.start() - 250):m.start(\"role\")]):\n                continue", "            pass"),
 (ST, "if _ITS.search(before) and _A_PART_OF.search(", "if _ITS.search(before) or _A_PART_OF.search("),
 (ST, "if _ITS.search(before) and _A_PART_OF.search(", "if _A_PART_OF.search("),
 (ST, 'return re.sub(r"[’\']s$", "", re.sub(r"\\s+", " ", n).strip(" .,"))', 'return re.sub(r"\\s+", " ", n).strip(" .,")'),
 (X, 'for m in S.moves(text, f.get("company", "")):', 'for m in S.moves(text):'),
 (C, "MARGIN_DROP_FACTOR = 0.50", "MARGIN_DROP_FACTOR = 1.0"), (C, "MARGIN_TOLERANCE = 1.0", "MARGIN_TOLERANCE = 0.0"), (C, "MARGIN_TOLERANCE = 1.0", "MARGIN_TOLERANCE = 3.0"),
 (C, "INDUSTRY_MIN = 3", "INDUSTRY_MIN = 1"), (C, "INDUSTRY_MIN = 3", "INDUSTRY_MIN = 4"), (C, "SAYS_SO = 50", "SAYS_SO = 25"), (C, "SAYS_SO = 50", "SAYS_SO = 75"),
 (C, "RATE_BREADTH = ((0.0, 0), (0.25, 50), (0.50, 100))", "RATE_BREADTH = ((0.0, 0), (0.25, 90), (0.50, 100))"),
 (C, "RATE_BREADTH = ((0.0, 0), (0.25, 50), (0.50, 100))", "RATE_BREADTH = ((0.0, 0), (0.25, 50), (0.90, 100))"),
 (C, "CONDITION_WEIGHTS = (0.60, 0.40)", "CONDITION_WEIGHTS = (0.50, 0.50)"),
 (C, "RATE_NEWER = ((2, 100), (8, 60), (15, 0))", "RATE_NEWER = ((5, 100), (8, 60), (15, 0))"),
 (C, "RATE_NEWER = ((2, 100), (8, 60), (15, 0))", "RATE_NEWER = ((2, 100), (8, 30), (15, 0))"),
 (C, "RATE_NEWER = ((2, 100), (8, 60), (15, 0))", "RATE_NEWER = ((2, 100), (8, 60), (25, 0))"),
 (C, "HISTORY_EDGE_DAYS = 10", "HISTORY_EDGE_DAYS = 0"), (C, "HISTORY_EDGE_DAYS = 10", "HISTORY_EDGE_DAYS = 400"),
 (R, "    if co.first_traded is not None and co.first_traded < co.listed:", "    if co.first_traded is not None and co.first_traded <= co.listed and False:"),
 (R, "        if co.history_from is not None and (co.first_traded - co.history_from).days <= K.HISTORY_EDGE_DAYS:\n            return None, True", "        pass"),
 (R, "(co.first_traded - co.history_from).days <= K.HISTORY_EDGE_DAYS:", "(co.first_traded - co.history_from).days < K.HISTORY_EDGE_DAYS:"),
 (R, "        return co.first_traded, False", "        return co.listed, False"),
 (R, '"score": 0.0 if older else scale(y, K.RATE_NEWER)', '"score": scale(y, K.RATE_NEWER)'),
 (R, "and (debut(co)[1] or (y is not None and y > K.OLDER_YEARS))", "and (y is not None and y > K.OLDER_YEARS)"),
 (C, "BREAKOUT_SESSIONS = 40", "BREAKOUT_SESSIONS = 9"), (C, "BREAKOUT_SESSIONS = 40", "BREAKOUT_SESSIONS = 150"),
 (C, "NEAR_HIGH = 0.05", "NEAR_HIGH = 0.15"), (C, "NEAR_HIGH = 0.05", "NEAR_HIGH = 0.01"),
 (C, '"breakout": 100,', '"breakout": 80,'), (C, '"breakout_flawed": 60,', '"breakout_flawed": 90,'), (C, '"forming": 70,', '"forming": 50,'),
 (C, '"forming_flawed": 35,', '"forming_flawed": 60,'), (C, '"extended": 45,', '"extended": 20,'), (C, '"high_no_base": 25,', '"high_no_base": 50,'),
 (C, "NOT_AT_HIGH = 0.70", "NOT_AT_HIGH = 1.0"), (C, "PIVOT_REACH = 0.10", "PIVOT_REACH = 0.30"), (C, "PIVOT_REACH = 0.10", "PIVOT_REACH = 0.02"),
 (C, "FLAWED_POWER = 2", "FLAWED_POWER = 1"),
 (C, '("new", "Something new", 55), ("high", "New high off a proper base", 30), ("newer", "Newer company", 15)', '("new", "Something new", 40), ("high", "New high off a proper base", 30), ("newer", "Newer company", 30)'),
 (C, '("new", "Something new", 55), ("high", "New high off a proper base", 30), ("newer", "Newer company", 15)', '("new", "Something new", 55), ("high", "New high off a proper base", 15), ("newer", "Newer company", 30)'),
 (C, '(85, "A+"), (75, "A")', '(90, "A+"), (75, "A")'), (C, '(75, "A"), (65, "B+")', '(70, "A"), (65, "B+")'), (C, '(65, "B+"), (55, "B")', '(60, "B+"), (55, "B")'),
 (C, '(55, "B"), (40, "C")', '(50, "B"), (40, "C")'), (C, '(40, "C"), (25, "D")', '(35, "C"), (25, "D")'), (C, '(25, "D"), (0, "E")', '(20, "D"), (0, "E")'),
 (C, 'LAUNCH_SUBJECTS = ("Product launch", "Adoption of new line(s) of business")', 'LAUNCH_SUBJECTS = ("Product launch",)'),
 (C, 'LAUNCH_TITLES = ("Press Release", "Press Release (Revised)", "Updates", "General Updates")', 'LAUNCH_TITLES = ("Press Release", "Press Release (Revised)", "Updates", "General Updates", "Outcome of Board Meeting")'),
 (C, 'OFFER_SUBJECTS = ("Public Announcement-Open Offer", "Open Offer")', 'OFFER_SUBJECTS = ("Open Offer",)'),
 # ---- rules
 (R, "    if x <= pts[0][0]:\n        return float(pts[0][1])", "    if x < pts[0][0]:\n        return float(pts[-1][1])"),
 (R, "    return float(pts[-1][1])\n\n\ndef grade", "    return float(pts[0][1])\n\n\ndef grade"),
 (R, "return next(g for floor, g in K.GRADES if score >= floor)", "return next(g for floor, g in K.GRADES if score > floor)"),
 (R, "return d is not None and co.as_of - dt.timedelta(days=days) <= d <= co.as_of", "return d is not None and co.as_of - dt.timedelta(days=days) <= d"),
 (R, "return d is not None and co.as_of - dt.timedelta(days=days) <= d <= co.as_of", "return d is not None and co.as_of - dt.timedelta(days=days) < d <= co.as_of"),
 (R, "(co.as_of - d).days / 365.25", "(co.as_of - d).days / 300"),
 (R, 'if not inside(co, f["date"], K.WINDOW_DAYS) or f["date"] in days:', 'if not inside(co, f["date"], K.WINDOW_DAYS):'),
 (R, 'if f["category"] in K.LAUNCH_SUBJECTS or (f["category"] in K.LAUNCH_TITLES and T.launch_title(f["headline"])):', 'if f["category"] in K.LAUNCH_SUBJECTS or (f["category"] in K.LAUNCH_TITLES):'),
 (R, 'if f["category"] in K.LAUNCH_SUBJECTS or (f["category"] in K.LAUNCH_TITLES and T.launch_title(f["headline"])):', 'if f["category"] in K.LAUNCH_SUBJECTS or T.launch_title(f["headline"]):'),
 (R, "        return rs[-1:]", "        return rs"), (R, "        return rs[-1:]", "        return rs[:1]"),
 (R, 'return [r for r in co.read if r["kind"] == kind and inside(co, r["date"], K.TALK_DAYS)]', 'return [r for r in co.read if r["kind"] == kind]'),
 (R, "    return kind, sum(int(r[topic]) for r in docs) / len(docs), len(docs)", "    return kind, sum(int(r[topic]) for r in docs), len(docs)"),
 (R, "return co.rank is not None and co.rank <= K.MAMMOTH_RANK and (debut(co)[1] or (y is not None and y > K.OLDER_YEARS))", "return co.rank is not None and co.rank <= K.MAMMOTH_RANK"),
 (R, "return co.rank is not None and co.rank <= K.MAMMOTH_RANK and (debut(co)[1] or (y is not None and y > K.OLDER_YEARS))", "return debut(co)[1] or (y is not None and y > K.OLDER_YEARS)"),
 (R, "return co.rank is not None and co.rank <= K.MAMMOTH_RANK and (debut(co)[1]", "return co.rank is not None and co.rank < K.MAMMOTH_RANK and (debut(co)[1]"),
 (R, "    evidence = max(filed, said or 0.0)", "    evidence = filed"), (R, "    evidence = max(filed, said or 0.0)", "    evidence = said or 0.0"),
 (R, "    evidence = max(filed, said or 0.0)", "    evidence = (filed + (said or 0.0)) / 2"),
 (R, "sells = K.SELLS_UNKNOWN if co.sales_growth is None else scale(co.sales_growth, K.SELLS)", "sells = 1.0"),
 (R, "score = evidence * sells * (K.MAMMOTH_FACTOR if big else 1.0)", "score = evidence * sells"),
 (R, 'said = None if tk is None else scale(tk[1], K.RATE_TALK[tk[0]])', 'said = None if tk is None else scale(tk[1], K.RATE_TALK["transcript"])'),
 (R, 'ms = sorted((m for m in co.moves if inside(co, m["date"], K.WINDOW_DAYS)), key=lambda m: m["date"])', 'ms = sorted(co.moves, key=lambda m: m["date"])'),
 (R, '        if any(o["seat"] == m["seat"] and o["date"] > m["date"] and S.same_person(o["name"], m["name"]) for o in outs):\n            continue', '        pass'),
 (R, 'left = [o for o in outs if o["seat"] == S.CHIEF and not S.same_person(o["name"], m["name"])', 'left = [o for o in outs if o["seat"] == S.CHIEF'),
 (R, 'left = [o for o in outs if o["seat"] == S.CHIEF and not S.same_person(o["name"], m["name"])', 'left = [o for o in outs if not S.same_person(o["name"], m["name"])'),
 (R, 'and abs((day(o["date"]) - d).days) <= K.SUCCESSION_DAYS]', 'and abs((day(o["date"]) - d).days) < K.SUCCESSION_DAYS]'),
 (R, 'and abs((day(o["date"]) - d).days) <= K.SUCCESSION_DAYS]', 'and (day(o["date"]) - d).days <= K.SUCCESSION_DAYS]'),
 (R, 'if not (left or m.get("succession")):', 'if not left:'), (R, 'if not (left or m.get("succession")):', 'if False:'),
 (R, 'if kind not in found or (kind.startswith("chief") and found[kind]["date"] <= m["date"]):', 'if kind not in found:'),
 (R, '    if "chief" in found:\n        found.pop("chief_unconfirmed", None)', '    pass'),
 (R, 'offers = [f for f in co.filings if f["category"] in K.OFFER_SUBJECTS and inside(co, f["date"], K.WINDOW_DAYS)]', 'offers = [f for f in co.filings if f["category"] in K.OFFER_SUBJECTS]'),
 (R, 'best = max(found, key=lambda k: K.RATE_MANAGEMENT[k], default=None)', 'best = min(found, key=lambda k: K.RATE_MANAGEMENT[k], default=None)'),
 (R, '"left": [o for o in outs if o["seat"] == S.CHIEF]}', '"left": outs}'),
 (R, "return sum(1 for r in docs if int(r[topic]) >= K.CONDITION_SENTENCES)", "return sum(1 for r in docs if int(r[topic]) > K.CONDITION_SENTENCES)"),
 (R, "return co.opm is not None and co.opm_year_ago is not None and co.opm < co.opm_year_ago - K.MARGIN_TOLERANCE", "return co.opm is not None and co.opm_year_ago is not None and co.opm <= co.opm_year_ago - K.MARGIN_TOLERANCE"),
 (R, "return co.opm is not None and co.opm_year_ago is not None and co.opm < co.opm_year_ago - K.MARGIN_TOLERANCE", "return co.opm is not None and co.opm_year_ago is not None and co.opm > co.opm_year_ago - K.MARGIN_TOLERANCE"),
 (R, "        which = max(K.CONDITIONS, key=lambda t: counts[t])", "        which = min(K.CONDITIONS, key=lambda t: counts[t])"),
 (R, "        if margin_lower(co):\n            own *= K.MARGIN_DROP_FACTOR", "        pass"),
 (R, "        wide_topic = max(K.CONDITIONS, key=lambda t: breadth[t])", "        wide_topic = min(K.CONDITIONS, key=lambda t: breadth[t])"),
 (R, "score = sum(v * w for v, w in known) / sum(w for _, w in known) if known else None", "score = sum(v * w for v, w in known) if known else None"),
 (R, "score = sum(v * w for v, w in known) / sum(w for _, w in known) if known else None", "score = max(v for v, w in known) if known else None"),
 (R, "counts = {t: says(co, t) for t in K.CONDITIONS} if has_documents(co) else None", "counts = {t: says(co, t) for t in K.CONDITIONS}"),
 (R, "    return lv is not None and lv >= K.SAYS_SO", "    return lv is not None and lv > K.SAYS_SO"),
 (R, '"score": 0.0 if older else scale(y, K.RATE_NEWER)', '"score": 0.0 if older else (100.0 if y is not None else None)'),
 (R, "at_high = below is not None and below <= K.NEAR_HIGH", "at_high = below is not None and below < K.NEAR_HIGH"),
 (R, 'quality = 1.0 if p.get("qualifies") else (p.get("score") or 0.0) ** K.FLAWED_POWER', 'quality = 1.0'),
 (R, 'if p.get("stage") == "breakout" and now is not None and now >= 0:', 'if p.get("stage") == "breakout" and now is not None and now > 0:'),
 (R, 'if p.get("stage") == "breakout" and now is not None and now >= 0:', 'if p.get("stage") == "breakout":'),
 (R, "if since is not None and since <= K.BREAKOUT_SESSIONS:", "if since is not None and since < K.BREAKOUT_SESSIONS:"),
 (R, "if since is not None and since <= K.BREAKOUT_SESSIONS:", "if since:"),
 (R, 'state = "breakout" if p.get("qualifies") else "breakout_flawed"', 'state = "breakout"'),
 (R, "v = K.RATE_HIGH[state] * quality * (1.0 if at_high else K.NOT_AT_HIGH)", "v = K.RATE_HIGH[state] * quality"),
 (R, "            elif at_high:\n                state, v", "            elif True:\n                state, v"),
 (R, 'state, v = "extended", K.RATE_HIGH["extended"] * quality', 'state, v = "extended", K.RATE_HIGH["extended"]'),
 (R, 'and close and close >= p["pivot"] * (1 - K.PIVOT_REACH):', 'and close and close > p["pivot"] * (1 - K.PIVOT_REACH):'),
 (R, 'and close and close >= p["pivot"] * (1 - K.PIVOT_REACH):', 'and close:'),
 (R, 'state = "forming" if p.get("qualifies") else "forming_flawed"', 'state = "forming"'),
 (R, "        if v > best[0]:", "        if v < best[0]:"), (R, "        if v > best[0]:", "        if True:"),
 (R, 'best = (float(K.RATE_HIGH["high_no_base"]) if at_high else 0.0, "high_no_base" if at_high else "none", None)', 'best = (0.0, "none", None)'),
 (R, 'vs = sorted((parts[k]["score"] or 0.0 for k in ("product", "management", "conditions")), reverse=True)', 'vs = sorted((parts[k]["score"] or 0.0 for k in ("product", "management", "conditions")))'),
 (R, 'vs = sorted((parts[k]["score"] or 0.0 for k in ("product", "management", "conditions")), reverse=True)', 'vs = sorted((parts[k]["score"] or 0.0 for k in ("product", "management")), reverse=True)'),
 (R, "total = sum(scores[k] * w for k, _, w in K.WEIGHTS) / sum(w for _, _, w in K.WEIGHTS)", "total = sum(scores[k] * w for k, _, w in K.WEIGHTS) / 90"),
 (R, '"conditions": conditions(co, breadth),', '"conditions": conditions(co),'),
 # ---- text
 (T, "MIN_CHARS, MAX_CHARS = 40, 700", "MIN_CHARS, MAX_CHARS = 20, 700"), (T, "MIN_CHARS, MAX_CHARS = 40, 700", "MIN_CHARS, MAX_CHARS = 40, 5000"),
 (T, 'if MIN_CHARS <= len(s) <= MAX_CHARS and not s.endswith("?"):', 'if MIN_CHARS <= len(s) <= MAX_CHARS:'),
 (T, 'if MIN_CHARS <= len(s) <= MAX_CHARS and not s.endswith("?"):', 'if MIN_CHARS < len(s) <= MAX_CHARS and not s.endswith("?"):'),
 (T, '            if _ABBREV.search(piece):', '            if False:'),
 (T, '(?:(?<=[.!?])|(?<=[.!?][\\"”’)]))', '(?<=[.!?])[\\"”’)]*'),
 (T, 'para.replace("-\\n", "").replace("\\n", " ")', 'para.replace("\\n", " ")'),
 (T, "return bool(_NEW_THING.search(s) or _LAUNCHED_THING.search(s)) and not _NOT_NEW.search(s)", "return bool(_NEW_THING.search(s) or _LAUNCHED_THING.search(s))"),
 (T, "return bool(_NEW_THING.search(s) or _LAUNCHED_THING.search(s)) and not _NOT_NEW.search(s)", "return bool(_NEW_THING.search(s)) and not _NOT_NEW.search(s)"),
 (T, "return bool(_NEW_THING.search(s) or _LAUNCHED_THING.search(s)) and not _NOT_NEW.search(s)", "return bool(_LAUNCHED_THING.search(s)) and not _NOT_NEW.search(s)"),
 (T, "return bool(_SHORTAGE.search(s)) and not _NOT_SHORTAGE.search(s)", "return bool(_SHORTAGE.search(s))"),
 (T, 'return bool(_PRICE_UP.search(_INPUT.sub(" ", s))) and not _NOT_PRICE_UP.search(s)', 'return bool(_PRICE_UP.search(s)) and not _NOT_PRICE_UP.search(s)'),
 (T, 'return bool(_PRICE_UP.search(_INPUT.sub(" ", s))) and not _NOT_PRICE_UP.search(s)', 'return bool(_PRICE_UP.search(_INPUT.sub(" ", s)))'),
 (T, "        if percent(s) is not None and _SALES.search(s):", "        if percent(s) is not None:"),
 (T, "        if percent(s) is not None and _SALES.search(s):\n            out.append(SHARE)", "        pass\n    if percent(s) is not None and _SALES.search(s):\n        out.append(SHARE)"),
 (T, "    if _NOT_NEW.search(title) or _NOT_A_PRODUCT.search(title):\n        return False", "    if _NOT_NEW.search(title):\n        return False"),
 (T, "    return bool(_LAUNCH.search(title) or _NEW_THING.search(title))", "    return True"),
 (T, 'title = m.group(1) if m else', 'title = headline if m else'),
 # ---- seats
 (ST, "            if _LESSER.search(before) or _COMMITTEE.match(after):\n                continue", "            if _COMMITTEE.match(after):\n                continue"),
 (ST, "            if _LESSER.search(before) or _COMMITTEE.match(after):\n                continue", "            if _LESSER.search(before):\n                continue"),
 (ST, "            if seat == CHIEF and _OF_A_PART.match(after):\n                continue", "            pass"),
 (ST, "            if seat != CHIEF and more:", "            if False:"),
 (ST, '            if move == "in" and ((m.groupdict().get("re") or "") or _NOT_NEW.search(flat[max(0, m.start() - 60):m.end() + 40])):\n                continue', '            pass'),
 (ST, '((m.groupdict().get("re") or "") or _NOT_NEW.search(flat[max(0, m.start() - 60):m.end() + 40]))', '(m.groupdict().get("re") or "")'),
 (ST, "if len(name) < 4 or any(s == seat and mv == move and same_person(n, name) for mv, s, n in seen):", "if len(name) < 4:"),
 (ST, "    found.sort(key=lambda f: f.pop(\"at\"))", "    [f.pop(\"at\") for f in found]"),
 (ST, "    if set(wa) <= set(wb) or set(wb) <= set(wa):\n        return True", "    pass"),
 (ST, "    return wa[-1] == wb[-1] and wa[0][0] == wb[0][0]", "    return wa[-1] == wb[-1]"),
 (ST, "    return wa[-1] == wb[-1] and wa[0][0] == wb[0][0]", "    return False"),
 (ST, "    if not wa or not wb:\n        return False", "    if not wa or not wb:\n        return True"),
 (ST, "    if re.search(_CFO, r, I):\n        return CFO", "    pass"),
 # ---- extract
 (X, "        if norm in seen:\n            continue", "        pass"),
 (X, '        if f["category"] not in K.SEAT_SUBJECTS:\n            continue', '        pass'),
 (X, 'for source, text in (("letter", letter), ("headline", f["headline"])):', 'for source, text in (("headline", f["headline"]), ("letter", letter)):'),
 (X, 'succession = int(S.says_succession(letter) or S.says_succession(f["headline"]))', 'succession = 0'),
 (X, '                if any(a["move"] == m["move"] and a["seat"] == m["seat"] and S.same_person(a["name"], m["name"]) for a in seen):\n                    continue', '                pass'),
 (X, '    if doc["kind"] == "filing":\n        row["subject"] = subject(text)\n        return row, []', '    row["subject"] = subject(text)'),
 (X, 'p = T.percent(s) if t == T.SHARE else None', 'p = None'),
 # ---- scan
 (SC, "peers = [flags for sym, flags in by.get(c.industry, []) if sym != c.symbol]", "peers = [flags for sym, flags in by.get(c.industry, [])]"),
 (SC, "out[c.symbol] = None if len(peers) < K.INDUSTRY_MIN else", "out[c.symbol] = None if len(peers) <= K.INDUSTRY_MIN else"),
 (SC, "        if c.industry and R.has_documents(c):", "        if c.industry:"), (SC, "        if c.industry and R.has_documents(c):", "        if R.has_documents(c):"),
 (SC, 'return sorted(recs, key=lambda r: (-r["score"], r["symbol"]))', 'return sorted(recs, key=lambda r: (r["score"], r["symbol"]))'),
 (SC, '    ev.sort(key=lambda e: (e["date"], -order.get(e["kind"], 9)), reverse=True)', '    ev.sort(key=lambda e: (e["date"], -order.get(e["kind"], 9)))'),
 (SC, "        if key in seen:\n            continue", "        pass"),
 (SC, '    if (rec["product"] or 0) >= 40:', '    if (rec["product"] or 0) >= 101:'),
 (SC, '"filings": sum(1 for f in co.filings if R.inside(co, f["date"], K.WINDOW_DAYS)),', '"filings": 0,'),
]
print(f"{len(MUTS)} mutations")
survived, missing = [], []
for i, (name, old, new) in enumerate(MUTS, 1):
    fresh()
    p = M / name
    src = p.read_text()
    if src.count(old) != 1:
        missing.append((name, old[:70], src.count(old)))
        continue
    p.write_text(src.replace(old, new))
    failed, line = run()
    if not failed and re.fullmatch(r"\d+ passed in .*", line):
        survived.append((name, old[:90], new[:60]))
        print(f"  SURVIVED {i}: {name}: {old[:90]!r} -> {new[:60]!r}")
print(f"\n{len(MUTS) - len(survived) - len(missing)} caught, {len(survived)} survived, {len(missing)} not applied")
for m in missing:
    print("  NOT APPLIED (the text is not there exactly once):", m)
sys.exit(1 if survived or missing else 0)
