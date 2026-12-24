"""
evaluate.py — the last SupplyDemand run checked against the files it was made from, by other routes than the scan's own.

    python3 evaluate.py      # writes SUPPLY_DEMAND_EVAL.md and _eval.json; exit 1 on a hard failure

  S1  every company run has a page and a record
  S2  each rating is the stated arithmetic, done again from its parts
  S3  every quote the model gave is in the source it names (the sources built again from the files)
  S4  the shares, the promoters' stake and the float are the shareholding file's own (read again, unparsed)
  S5  the volume figures are the price file's: the 3-month average and the last session's ratio done again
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
import verify as V            # noqa: E402

import config as K           # noqa: E402
import judge as J            # noqa: E402
import scan as SC            # noqa: E402


def load() -> tuple[dict, list[dict]]:
    with gzip.open(SC.OUT / "supply_demand_latest.json.gz", "rt", encoding="utf-8") as f:
        d = json.load(f)
    return d["meta"], d["companies"]


def s1(meta, recs) -> dict:
    missing = [s for s in meta["symbols"] if not (SC.OUT / "companies" / f"{s}.md").exists() or s not in {r["symbol"] for r in recs}]
    return {"companies": len(recs), "missing": missing, "ok": not missing}


def s2(recs) -> dict:
    faults = []
    for r in recs:
        known = [(r["parts"][k], w) for k, _, w in K.WEIGHTS if r["parts"].get(k) is not None]
        base = sum(v * w for v, w in known) / sum(w for _, w in known) if known else 0.0
        want = max(0.0, min(100.0, base + r["rating"]["bonus"] - r["rating"]["penalty"]))
        if abs(want - r["rating"]["score"]) > 1e-6 or M.grade(want, K.GRADES) != r["rating"]["grade"]:
            faults.append(r["symbol"])
        if r["management"].get("kind") and K.RATE_MANAGEMENT[r["management"]["kind"]] != r["parts"]["management"]:
            faults.append(r["symbol"] + " management")
    return {"checked": len(recs), "faults": faults, "ok": not faults}


def s3(meta, recs) -> dict:
    cos, _ = SC.gather([r["symbol"] for r in recs], meta["as_of"])
    by = {c["symbol"]: c for c in cos}
    quotes, missing = 0, []
    for r in recs:
        mg = r["management"]
        if mg.get("fallback"):
            continue
        _, sources = J.management_prompt(dict(by[r["symbol"]], call=SC.latest_call(r["symbol"], meta["as_of"])))
        for e in mg.get("evidence", []):
            quotes += 1
            if not V.found(e["quote"], sources.get(e["source"], "")):
                missing.append((r["symbol"], e["source"], e["quote"][:60]))
        for x in r["buybacks"].get("buybacks", []):
            quotes += 1
            row = next((f for f in J.buyback_filings(by[r["symbol"]]["filings"], meta["as_of"])[-12:]
                        if r["buybacks"]["sources"].get(x["doc"], "").startswith(f["date"])), None)
            text = (row["headline"] + " " + S.filing_text(r["symbol"], row["ann_id"])) if row else ""
            if not V.found(x["quote"], text):
                missing.append((r["symbol"], x["doc"], x["quote"][:60]))
    return {"quotes": quotes, "not_found": missing, "ok": not missing}


def s4(recs) -> dict:
    raw: dict[tuple, dict] = {}
    with gzip.open(S.SHP / "_categories.csv.gz", "rt", newline="", encoding="utf-8") as f:
        for x in csv.DictReader(f):
            raw[(x["symbol"], x["quarter_end"], x["category"])] = x
    faults = []
    for r in recs:
        st = r["stake"]
        if st.get("quarter") is None:
            continue
        tot = raw.get((r["symbol"], st["quarter"], "ShareholdingPattern"))
        pro = raw.get((r["symbol"], st["quarter"], "ShareholdingOfPromoterAndPromoterGroup"))
        if not tot or abs(float(tot["shares"]) - st["total_shares"]) > 0.5:
            faults.append(f"{r['symbol']} shares")
        if pro and abs(float(pro["pct"]) - st["promoter"]) > 1e-9:
            faults.append(f"{r['symbol']} promoter")
    return {"faults": faults, "ok": not faults}


def s5(meta, recs) -> dict:
    faults = []
    for r in recs:
        b = S.bars(r["symbol"], meta["as_of"])
        if not b or not r["daily"]:
            continue
        i = b.index_on(meta["as_of"])
        avg = sum(b.v[i - K.AVG_SESSIONS:i]) / K.AVG_SESSIONS
        last = r["daily"][-1]
        if last["date"] != b.dates[i] or abs(last["vs_average"] - (b.v[i] / avg - 1)) > 1e-9:
            faults.append(r["symbol"])
    return {"faults": faults, "ok": not faults}


def run() -> dict:
    meta, recs = load()
    res = {"as_of": meta["as_of"], "S1": s1(meta, recs), "S2": s2(recs), "S3": s3(meta, recs), "S4": s4(recs), "S5": s5(meta, recs)}
    res["hard_failures"] = [k for k in ("S1", "S2", "S3", "S4", "S5") if not res[k]["ok"]]
    return res


def write(res: dict) -> None:
    rows = [("S1", "every company run has a page and a record", f"{res['S1']['companies']} companies; missing {res['S1']['missing'] or 'none'}"),
            ("S2", "each rating is the stated arithmetic, done again", f"{res['S2']['checked']} ratings; faults {res['S2']['faults'] or 'none'}"),
            ("S3", "every quote the model gave is in the source it names", f"{res['S3']['quotes']} quotes; not found {len(res['S3']['not_found'])}"),
            ("S4", "shares and stakes are the shareholding file's own", f"faults {res['S4']['faults'] or 'none'}"),
            ("S5", "the volume figures are the price file's", f"faults {res['S5']['faults'] or 'none'}")]
    L_ = ["# SupplyDemand — evaluation of the last run", "", f"Run of {res['as_of']}.", "", "| Check | What | Result | |", "|---|---|---|---|"]
    L_ += [f"| {k} | {w} | {r} | {'pass' if res[k]['ok'] else '**FAIL**'} |" for k, w, r in rows]
    L_ += ["", "**All hard checks pass.**" if not res["hard_failures"] else f"**Hard failures: {', '.join(res['hard_failures'])}.**"]
    (SC.OUT / "SUPPLY_DEMAND_EVAL.md").write_text("\n".join(L_) + "\n", encoding="utf-8")
    (SC.OUT / "_eval.json").write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")


if __name__ == "__main__":
    r = run()
    write(r)
    print(f"wrote {SC.OUT / 'SUPPLY_DEMAND_EVAL.md'}; " + ("all hard checks pass" if not r["hard_failures"] else f"HARD FAILURES: {r['hard_failures']}"))
    sys.exit(1 if r["hard_failures"] else 0)
