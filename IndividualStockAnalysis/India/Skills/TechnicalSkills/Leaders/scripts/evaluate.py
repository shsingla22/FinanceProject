"""
evaluate.py — the last Leaders run checked against the files it was made from, by other routes than the scan's own.

    python3 evaluate.py      # writes LEADERS_EVAL.md and _eval.json; exit 1 on a hard failure

  L1  every company run has a page and a record
  L2  each rating is the stated arithmetic, done again from its parts
  L3  each RS rating is the share of _rs.csv's 52-week changes below the company's, counted again
  L4  each group place is the group's ranking done again from the EarningsGrowth file, and the model's leader and
      same-field companies are members of the group table it was given
  L5  the market correction is the ChartPattern scan's (the Nifty 500's deepest fall of the year)
"""
from __future__ import annotations

import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
sys.path.insert(0, str(HERE))
import md as M                # noqa: E402
import stocks as S            # noqa: E402

import config as K           # noqa: E402
import rules as R            # noqa: E402
import scan as SC            # noqa: E402


def load() -> tuple[dict, list[dict]]:
    with gzip.open(SC.OUT / "leaders_latest.json.gz", "rt", encoding="utf-8") as f:
        d = json.load(f)
    return d["meta"], d["companies"]


def run() -> dict:
    meta, recs = load()
    res = {"as_of": meta["as_of"]}
    missing = [s for s in meta["symbols"] if not (SC.OUT / "companies" / f"{s}.md").exists() or s not in {r["symbol"] for r in recs}]
    res["L1"] = {"companies": len(recs), "missing": missing, "ok": not missing}
    faults = []
    for r in recs:
        known = [(r["parts"][k], w) for k, _, w in K.WEIGHTS if r["parts"].get(k) is not None]
        base = sum(v * w for v, w in known) / sum(w for _, w in known) if known else 0.0
        want = max(0.0, min(100.0, base - r["rating"]["penalty"]))
        pen = (K.RS_LINE_POINTS if r["rs_line"].get("sinking") else 0) + (K.RS_LINE_POINTS if r["rs_line"].get("sharp") else 0) + (K.BOTTOM_POINTS if r["bottom"].get("at_bottom") else 0)
        if abs(want - r["rating"]["score"]) > 1e-6 or M.grade(want, K.GRADES) != r["rating"]["grade"] or pen != r["rating"]["penalty"]:
            faults.append(r["symbol"])
    res["L2"] = {"checked": len(recs), "faults": faults, "ok": not faults}
    rs = S.rows(SC.OUT / "_rs.csv")
    changes = [float(x["change"]) for x in rs if x["change"]]
    faults = []
    for r in recs:
        x = r["rs"].get("change")
        if x is None:
            continue
        want = max(1, min(99, int(round(99 * sum(1 for y in changes if y < x) / len(changes)))))
        if want != r["rs"]["rating"]:
            faults.append(r["symbol"])
    res["L3"] = {"checked": len(recs), "companies_ranked": len(changes), "faults": faults, "ok": not faults}
    earnings, _ = S.earnings()
    rsmap = {x["symbol"]: {"change": float(x["change"]) if x["change"] else None} for x in rs}
    groups = SC.groups(earnings, rsmap)
    faults = []
    for r in recs:
        name, members = groups.get(r["symbol"], (None, {}))
        place = next((g["place"] for g in R.group_rank(members) if g["symbol"] == r["symbol"]), None) if members else None
        if place != (r["me"] or {}).get("place") or len(members) != r["group_size"]:
            faults.append(f"{r['symbol']} place")
        given = {g["symbol"] for g in r["group"]}
        vd = r["verdict"]
        if vd.get("verdict") and (vd["leader"] not in given or any(s not in given for s in vd["same_field"])):
            faults.append(f"{r['symbol']} verdict names a company not given")
    res["L4"] = {"faults": faults, "ok": not faults}
    _, cmeta = S.charts()
    m = next(x for x in cmeta["market"] if x["index"] == S.MARKET_INDEX)
    same = all(m[k] == meta["market"][k] for k in ("dd_from", "dd_to", "max_drawdown"))
    res["L5"] = {"market": {k: m[k] for k in ("dd_from", "dd_to", "max_drawdown")}, "ok": same}
    res["hard_failures"] = [k for k in ("L1", "L2", "L3", "L4", "L5") if not res[k]["ok"]]
    return res


def write(res: dict) -> None:
    rows = [("L1", "every company run has a page and a record", f"{res['L1']['companies']} companies; missing {res['L1']['missing'] or 'none'}"),
            ("L2", "each rating is the stated arithmetic, done again", f"{res['L2']['checked']} ratings; faults {res['L2']['faults'] or 'none'}"),
            ("L3", "each RS rating counted again from _rs.csv", f"{res['L3']['companies_ranked']:,} companies ranked; faults {res['L3']['faults'] or 'none'}"),
            ("L4", "group places done again; the model named only companies given", f"faults {res['L4']['faults'] or 'none'}"),
            ("L5", "the correction is the ChartPattern scan's", f"{res['L5']['market']}")]
    L_ = ["# Leaders — evaluation of the last run", "", f"Run of {res['as_of']}.", "", "| Check | What | Result | |", "|---|---|---|---|"]
    L_ += [f"| {k} | {w} | {r} | {'pass' if res[k]['ok'] else '**FAIL**'} |" for k, w, r in rows]
    L_ += ["", "**All hard checks pass.**" if not res["hard_failures"] else f"**Hard failures: {', '.join(res['hard_failures'])}.**"]
    (SC.OUT / "LEADERS_EVAL.md").write_text("\n".join(L_) + "\n", encoding="utf-8")
    (SC.OUT / "_eval.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    r = run()
    write(r)
    print(f"wrote {SC.OUT / 'LEADERS_EVAL.md'}; " + ("all hard checks pass" if not r["hard_failures"] else f"HARD FAILURES: {r['hard_failures']}"))
    sys.exit(1 if r["hard_failures"] else 0)
