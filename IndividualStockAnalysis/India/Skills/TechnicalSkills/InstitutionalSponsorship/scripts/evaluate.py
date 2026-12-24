"""
evaluate.py — the last InstitutionalSponsorship run checked against the files it was made from, by other routes than the
scan's own.

    python3 evaluate.py      # writes INSTITUTIONAL_SPONSORSHIP_EVAL.md and _eval.json; exit 1 on a hard failure

  I1  every company run has a page and a record
  I2  each rating is the stated arithmetic, done again from its parts
  I3  each quarter's institutional share is foreign + domestic institutions as the shareholding file states them (read
      again, unparsed), and the trend's kind follows from those shares
  I4  every growth investor found is one the document lists, under names that are in the company's shareholders or deals
  I5  every deal shown is in the deals file, for that company and day
"""
from __future__ import annotations

import csv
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
import scan as SC            # noqa: E402


def load() -> tuple[dict, list[dict]]:
    with gzip.open(SC.OUT / "institutional_latest.json.gz", "rt", encoding="utf-8") as f:
        d = json.load(f)
    return d["meta"], d["companies"]


def run() -> dict:
    meta, recs = load()
    res = {"as_of": meta["as_of"]}
    missing = [s for s in meta["symbols"] if not (SC.OUT / "companies" / f"{s}.md").exists() or s not in {r["symbol"] for r in recs}]
    res["I1"] = {"companies": len(recs), "missing": missing, "ok": not missing}
    faults = []
    for r in recs:
        known = [(r["parts"][k], w) for k, _, w in K.WEIGHTS if r["parts"].get(k) is not None]
        base = sum(v * w for v, w in known) / sum(w for _, w in known) if known else 0.0
        want = max(0.0, min(100.0, base - r["rating"]["penalty"]))
        if abs(want - r["rating"]["score"]) > 1e-6 or M.grade(want, K.GRADES) != r["rating"]["grade"] or r["rating"]["penalty"] != r["over"]["points"]:
            faults.append(r["symbol"])
    res["I2"] = {"checked": len(recs), "faults": faults, "ok": not faults}
    raw: dict[tuple, float] = {}
    with gzip.open(S.SHP / "_categories.csv.gz", "rt", newline="", encoding="utf-8") as f:
        for x in csv.DictReader(f):
            if x["category"] in ("InstitutionsForeign", "InstitutionsDomestic") and x["pct"]:
                raw[(x["symbol"], x["quarter_end"])] = raw.get((x["symbol"], x["quarter_end"]), 0.0) + float(x["pct"])
    faults = []
    for r in recs:
        xs = []
        for q in r["rows"]:
            want = raw.get((r["symbol"], q["quarter"]), 0.0)
            xs.append(want)
            if abs(want - q["institutions_pct"]) > 1e-9:
                faults.append(f"{r['symbol']} {q['quarter']}")
        if len(xs) >= 2:
            ch, steps = xs[-1] - xs[0], sum(1 for a, z in zip(xs, xs[1:]) if z > a)
            kind = ("rising" if steps >= len(xs) - 2 else "up") if ch > K.FLAT else ("down" if ch < -K.FLAT else "flat")
            if kind != r["trend"]["kind"]:
                faults.append(f"{r['symbol']} trend")
    res["I3"] = {"faults": faults, "ok": not faults}
    shp, deals = S.shareholding(), S.deals()
    faults = []
    for r in recs:
        names = {h["name"] for q in (shp.get(r["symbol"]) or {}).get("holders", {}).values() for h in q} | {d["client"] for d in deals.get(r["symbol"], [])}
        for x in r["investors"]:
            if x["investor"] not in K.GROWTH_INVESTORS or any(n not in names for n in x["names"]):
                faults.append(f"{r['symbol']} {x['investor']}")
    res["I4"] = {"found": sum(len(r["investors"]) for r in recs), "faults": faults, "ok": not faults}
    faults = []
    for r in recs:
        have = {(d["date"], d["client"], d["side"], d["kind"]) for d in deals.get(r["symbol"], [])}
        for d in r["deals"]:
            if (d["date"], d["client"], d["side"], d["kind"]) not in have:
                faults.append(f"{r['symbol']} {d['date']} {d['client']}")
    res["I5"] = {"deals": sum(len(r["deals"]) for r in recs), "faults": faults, "ok": not faults}
    res["hard_failures"] = [k for k in ("I1", "I2", "I3", "I4", "I5") if not res[k]["ok"]]
    return res


def write(res: dict) -> None:
    rows = [("I1", "every company run has a page and a record", f"{res['I1']['companies']} companies; missing {res['I1']['missing'] or 'none'}"),
            ("I2", "each rating is the stated arithmetic, done again", f"{res['I2']['checked']} ratings; faults {res['I2']['faults'] or 'none'}"),
            ("I3", "institutional shares and trends from the shareholding file, read again", f"faults {res['I3']['faults'] or 'none'}"),
            ("I4", "growth investors are the document's, under names on file", f"{res['I4']['found']} found; faults {res['I4']['faults'] or 'none'}"),
            ("I5", "every deal shown is in the deals file", f"{res['I5']['deals']} deals; faults {res['I5']['faults'] or 'none'}")]
    L_ = ["# InstitutionalSponsorship — evaluation of the last run", "", f"Run of {res['as_of']}.", "", "| Check | What | Result | |", "|---|---|---|---|"]
    L_ += [f"| {k} | {w} | {r} | {'pass' if res[k]['ok'] else '**FAIL**'} |" for k, w, r in rows]
    L_ += ["", "**All hard checks pass.**" if not res["hard_failures"] else f"**Hard failures: {', '.join(res['hard_failures'])}.**"]
    (SC.OUT / "INSTITUTIONAL_SPONSORSHIP_EVAL.md").write_text("\n".join(L_) + "\n", encoding="utf-8")
    (SC.OUT / "_eval.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    r = run()
    write(r)
    print(f"wrote {SC.OUT / 'INSTITUTIONAL_SPONSORSHIP_EVAL.md'}; " + ("all hard checks pass" if not r["hard_failures"] else f"HARD FAILURES: {r['hard_failures']}"))
    sys.exit(1 if r["hard_failures"] else 0)
