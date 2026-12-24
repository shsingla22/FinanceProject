"""
scan.py — the SupplyDemand skill: is big volume demand showing at the key points, and is the supply of stock small and
in the hands of an entrepreneurial management?

    python3 scan.py --new-top 10            # the NewSkill's ten best-rated companies
    python3 scan.py --only SONACOMS,ETERNAL
    python3 scan.py --only SONACOMS --no-model   # without the reading model (the shareholding alone judges management)

Reads the prices, the ChartPattern and EarningsGrowth scans, the shareholding patterns (ShareholdingPattern/NSE), the
corporate actions, the filings and the NewSkill readings (common/stocks.py). Asks the reading model (Opus 5.5) who runs
each company and what its buyback filings say (judge.py). Writes, in Analysis/NiftyTotalMarketAnalysis/SupplyDemandAnalysis/:
  companies/{SYMBOL}.md      the daily volume, the volume at pullbacks, rallies and breakouts, the supply of stock, the
                             management's stake and kind, splits and buybacks, then the rating
  SUPPLY_DEMAND_REPORT.md    the companies run, side by side, and the method
  _supply_demand.csv, supply_demand_latest.json.gz   the same as data
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
sys.path.insert(0, str(HERE))
import llm as L               # noqa: E402
import md as M                # noqa: E402
import stocks as S            # noqa: E402

import config as K           # noqa: E402
import judge as J            # noqa: E402
import rules as R            # noqa: E402

OUT = S.ANALYSIS / "SupplyDemandAnalysis"
MGMT_WORDS = {"founder_led": "founder-led", "promoter_family_led": "promoter family runs it", "professional_with_stake": "a professional chief with a stake",
              "promoter_owned_professional_run": "promoter-owned, run by a hired chief",
              "professional_caretaker": "a professional caretaker", "mnc_subsidiary": "run for a foreign parent", "government": "a public-sector company", None: "—"}
CSV_FIELDS = ["symbol", "company", "score", "grade", "volume", "stake", "management", "supply", "bonus", "penalty", "updown", "rally", "pullback_volume",
              "breakout_volume", "shares", "promoter", "managers", "public", "promoter_change", "management_kind", "buybacks", "splits"]


def latest_call(symbol: str, as_of: str) -> str:
    calls = [d for d in S.documents(symbol, "transcript") if d["date"] <= as_of]
    return S.text_of(calls[-1]) if calls else ""


def gather(symbols: list[str], as_of: str) -> tuple[list[dict], dict]:
    earnings, _ = S.earnings()
    charts, _ = S.charts()
    news, _ = S.new_skill()
    shp, actions, filings, seats = S.shareholding(), S.corporate_actions(), S.filings(), S.seat_changes()
    latest_shares = [d["categories"][d["quarters"][0]].get(R.TOTAL, {}).get("shares") for d in shp.values() if d["quarters"]]
    everyone = [x for x in latest_shares if x]
    names = {u["symbol"]: u["company"] for u in S.universe()}
    out = []
    for sym in symbols:
        e, n = earnings.get(sym) or {}, news.get(sym) or {}
        out.append({"symbol": sym, "company": n.get("company") or names.get(sym, sym), "bars": S.bars(sym, as_of), "chart": charts.get(sym),
                    "earnings": e, "shp": shp.get(sym), "actions": actions.get(sym, []), "filings": filings.get(sym, []),
                    "seats": seats.get(sym, []), "business_today": n.get("business_today"), "summary": n.get("summary"),
                    "sales_cr": n.get("sales_ttm_cr"), "industry": e.get("industry") or n.get("industry"), "listed": e.get("listed")})
    return out, {"everyone_shares": everyone, "shp_companies": len(everyone)}


def analyse(c: dict, ctx: dict, as_of: str, use_model: bool = True, runner=None) -> dict:
    b = c["bars"]
    i = (b.index_on(as_of) if b else None)
    ud = R.updown(b, i) if i is not None else {"ratio": None, "ratio_score": None, "rally": None, "rally_score": None, "up_days": 0}
    pb = R.pullback(b, i) if i is not None else None
    bo = R.breakout_volume(b, c["chart"], i) if i is not None else None
    st = R.stake(c["shp"])
    sup = R.supply(st.get("total_shares"), ctx["everyone_shares"])
    if use_model:
        f = dict(c, call=latest_call(c["symbol"], as_of))
        mg = J.management(f, runner=runner)
        bb = J.buybacks(c["symbol"], c["filings"], as_of, runner=runner)
    else:
        mg = dict(J.fallback_management(c["shp"]), status="not asked")
        bb = {"buybacks": [], "filings": len(J.buyback_filings(c["filings"], as_of)), "status": "not asked"}
    growth = R.growth_company(c["earnings"])
    bonus, bkind = R.buyback_points(bb["buybacks"], growth)
    sp = R.splits(c["actions"], b, as_of)
    parts = {"volume": R.volume_score(ud, pb, bo), "stake": st.get("score"), "management": K.RATE_MANAGEMENT.get(mg.get("kind")),
             "supply": sup.get("score")}
    rating = R.rate(parts, bonus, R.split_points(sp))
    price = float(b.c[i]) if i is not None else None
    return {"symbol": c["symbol"], "company": c["company"], "as_of": as_of, "close": price, "daily": R.daily(b, i) if i is not None else [],
            "updown": ud, "pullback": pb, "breakout": bo, "stake": st, "supply": sup, "management": mg, "buybacks": bb, "growth_company": growth,
            "buyback_kind": bkind, "splits": sp, "parts": parts, "rating": rating,
            "market_value_cr": price * st["total_shares"] / 1e7 if price and st.get("total_shares") else None,
            "float_value_cr": price * st["public_shares"] / 1e7 if price and st.get("public_shares") else None}


# ------------------------------------------------------------------ the page

def page(r: dict) -> str:
    rt, st, sup, mg, ud, pb, bo = r["rating"], r["stake"], r["supply"], r["management"], r["updown"], r["pullback"], r["breakout"]
    L_ = [f"# {r['company']} ({r['symbol']}) — supply and demand", "",
          f"*Judged on {M.long_date(r['as_of'])}; last close ₹{M.num(r['close'], 2)}. Rating **{rt['grade']} {M.num(rt['score'])}**.*", "",
          "> Price is set by supply and demand. The best way to judge them is the daily volume: it should rise when the price rises, dry up "
          "when the price pulls back, and jump 40–50% above normal on a breakout. A small supply of stock, held largely by an "
          "entrepreneurial management, moves on less buying.", ""]
    L_ += ["## The daily volume, against the 3-month average", ""]
    L_ += M.table(["Session", "Close", "Move", "Volume", "Against the 3-month average"],
                  [[M.long_date(d["date"]), f"₹{M.num(d['close'], 2)}", M.pct(d["move"], True), M.num(d["volume"]), M.pct(d["vs_average"], True)] for d in r["daily"]], "lrrrr")
    L_ += ["", "## Volume at the key points", ""]
    rows = [["Up days against down days (last 50 sessions)", f"{M.num(ud['ratio'], 2)}× the volume on up days as on down days", M.num(ud["ratio_score"])],
            ["Volume on up days", f"{M.num(ud['rally'], 2)}× the 3-month average, on {ud['up_days']} up days", M.num(ud["rally_score"])]]
    if pb:
        rows.append(["The latest pullback", f"{M.long_date(pb['from'])} → {M.long_date(pb['to'])}: {M.pct(pb['fall'])} down over {pb['sessions']} sessions on "
                     f"{M.num(pb['volume_vs_average'], 2)}× the average volume — " + ("selling dried up" if (pb["volume_vs_average"] or 9) < 1 else "selling did not dry up"),
                     M.num(pb["score"])])
    else:
        rows.append(["The latest pullback", "no pullback of 3% or more in the last 40 sessions", "not judged"])
    if bo:
        rows.append(["Breakout volume", f"{bo['pattern']} breakout on {M.long_date(bo['date'])} over ₹{M.num(bo['pivot'], 2)}: {M.num(bo['volume_vs_average'], 2)}× normal "
                     "(the document asks for 1.4–1.5×)", M.num(bo["score"])])
    else:
        rows.append(["Breakout volume", "no ChartPattern breakout in the last 8 weeks", "not judged"])
    L_ += M.table(["What", "Found", "Score"], rows, "llr") + ["", f"**Volume: {M.num(r['parts']['volume'])}** — the average of the scores judged.", ""]
    L_ += ["## The supply of stock", ""]
    L_ += M.table(["", ""], [["Shares outstanding", M.shares(sup.get("shares"))],
                             ["Market value", M.crore(r["market_value_cr"])],
                             ["Floating supply (shares with the public)", f"{M.shares(st.get('public_shares'))} ({M.pct(st.get('public'))}), worth {M.crore(r['float_value_cr'])}"],
                             ["Against the universe", f"more shares outstanding at {M.pct(sup.get('more'), places=0)} of the companies on file" if sup.get("more") is not None else "—"]], "ll")
    L_ += ["", f"**Small supply: {M.num(sup.get('score'))}.** A small supply moves on less buying; it can fall as fast for the same reason.", ""]
    L_ += ["## Management's own stake", ""]
    if st.get("score") is None:
        L_ += ["No shareholding pattern on file.", ""]
    else:
        ch = f"{st['change'] * 100:+.2f} points since {M.long_date(st['since'])}" if st.get("change") is not None else "no earlier quarter on file"
        L_ += M.table(["", ""], [["Promoter group", M.pct(st["promoter"], places=2)], ["Directors and key managers (outside the promoter group)", M.pct(st["managers"], places=2)],
                                 ["The promoters' stake", ch + (" — **falling**" if st["fell"] else "")], ["Quarter", M.long_date(st["quarter"])]], "ll")
        L_ += ["", f"**Stake: {M.num(st['score'])}.**", ""]
    L_ += ["## Entrepreneurial management or caretakers", ""]
    if mg.get("fallback"):
        L_ += [f"*Not read by the model ({mg.get('status')}); judged {mg.get('why')}.*", ""]
    else:
        ch = mg.get("chief") or {}
        L_ += [f"**{MGMT_WORDS.get(mg['kind'])}** — read by {mg.get('model')}. Chief: {ch.get('name') or '—'} ({ch.get('role') or '—'}).", "", mg.get("why", ""), ""]
        L_ += [f"- *{e['source']}*: “{M.clip(e['quote'], 300)}”" for e in mg.get("evidence", [])] + [""]
    L_ += [f"**Management: {M.num(r['parts']['management'])}.**", ""]
    L_ += ["## Stock splits and bonus issues (two years)", ""]
    if r["splits"]:
        L_ += M.table(["Ex-date", "Kind", "What", "Shares multiplied", "Price run in the year before", "Note"],
                      [[M.long_date(s["date"]), s["kind"], s["purpose"], M.num(s["multiplies"], 1) + "×", M.pct(s["run_before"], True),
                        "; ".join(x for x in ("oversized" if s["oversized"] else "", "after a long run" if s["late"] else "") if x) or "—"] for s in r["splits"]], "lllrrl")
        L_ += ["", f"Points off: {R.split_points(r['splits'])}.", ""]
    else:
        L_ += ["None.", ""]
    L_ += ["## Buybacks (two years)", ""]
    bb = r["buybacks"]
    if bb["buybacks"]:
        L_ += M.table(["Announced", "Shares", "Of equity", "Amount", "Price", "Method", "Status"],
                      [[M.long_date(x.get("announced")), M.num(x.get("shares")), f"{x['pct_of_equity']:.2f}%" if isinstance(x.get("pct_of_equity"), (int, float)) else "—",
                        M.crore(x.get("amount_cr")), M.num(x.get("price"), 2), x.get("method"), x.get("status")] for x in bb["buybacks"]], "lrrrrll")
        L_ += ["", f"A growth company: {'yes' if r['growth_company'] else 'no'}. Points added: {rt['bonus']}.", ""]
        L_ += [f"- *{x['doc']}*: “{M.clip(x['quote'], 300)}”" for x in bb["buybacks"]] + [""]
    else:
        L_ += [("None in the filings." if not bb["filings"] else f"{bb['filings']} buyback filings; none read as a buyback ({bb.get('status')})."), ""]
    L_ += ["## The rating", ""]
    L_ += M.table(["Part", "Weight", "Score"], [[name, f"{w}%", M.num(r["parts"].get(k)) if r["parts"].get(k) is not None else "not judged"] for k, name, w in K.WEIGHTS]
                  + [["Buyback", "added", f"+{rt['bonus']}"], ["Splits", "taken off", f"−{rt['penalty']}"], ["**Rating**", "", f"**{rt['grade']} {M.num(rt['score'])}**"]], "lrr")
    L_ += ["", "*The model judges only the kind of management and reads the buyback filings; every quote shown was found in the source it names. "
           "Everything else is computed from the prices and the shareholding pattern.*"]
    return "\n".join(L_) + "\n"


def report(recs: list[dict], meta: dict) -> str:
    L_ = ["# Supply and demand — the companies run", "", f"Judged on {M.long_date(meta['as_of'])}: {len(recs)} companies ({meta['which']}). "
          f"Management judged by {L.MODEL}. Shares outstanding ranked against {meta['shp_companies']:,} companies with a shareholding pattern on file.", ""]
    rs = sorted(recs, key=lambda r: -r["rating"]["score"])
    L_ += M.table(["Company", "Rating", "Volume", "Up/down volume", "Pullback volume", "Breakout volume", "Shares", "Promoters", "Management", "Buyback", "Splits"],
                  [[f"[{r['company']}](companies/{r['symbol']}.md)", f"{r['rating']['grade']} {M.num(r['rating']['score'])}", M.num(r["parts"]["volume"]),
                    M.num(r["updown"]["ratio"], 2), M.num((r["pullback"] or {}).get("volume_vs_average"), 2), M.num((r["breakout"] or {}).get("volume_vs_average"), 2),
                    M.shares(r["supply"].get("shares")), M.pct(r["stake"].get("promoter")), MGMT_WORDS.get(r["management"].get("kind")),
                    r["buyback_kind"] or "—", len(r["splits"])] for r in rs], "lrrrrrrrlll")
    L_ += ["", "## Method", "", "Section 15 of the document, *Supply and demand — big volume demand at key points*. Each rule and its number is in "
           "`Skills/TechnicalSkills/SupplyDemand/scripts/config.py`; how it works is in `HOW_THE_SKILL_WORKS.md`.", ""]
    L_ += [f"- **{name}** ({w}%)" for _, name, w in K.WEIGHTS]
    L_ += ["- **Buyback**: up to +10 for a buyback of 10% or more of the shares at a growth company.", "- **Splits**: −10 for an oversized split (shares multiplied 4× or more), −10 for one after the price had doubled."]
    return "\n".join(L_) + "\n"


def record(r: dict) -> dict:
    return {"symbol": r["symbol"], "company": r["company"], "score": round(r["rating"]["score"], 2), "grade": r["rating"]["grade"],
            **{k: r["parts"].get(k) for k in ("volume", "stake", "management", "supply")}, "bonus": r["rating"]["bonus"], "penalty": r["rating"]["penalty"],
            "updown": r["updown"]["ratio"], "rally": r["updown"]["rally"], "pullback_volume": (r["pullback"] or {}).get("volume_vs_average"),
            "breakout_volume": (r["breakout"] or {}).get("volume_vs_average"), "shares": r["supply"].get("shares"), "promoter": r["stake"].get("promoter"),
            "managers": r["stake"].get("managers"), "public": r["stake"].get("public"), "promoter_change": r["stake"].get("change"),
            "management_kind": r["management"].get("kind"), "buybacks": len(r["buybacks"]["buybacks"]), "splits": len(r["splits"])}


def write(recs: list[dict], meta: dict) -> None:
    (OUT / "companies").mkdir(parents=True, exist_ok=True)
    for r in recs:
        (OUT / "companies" / f"{r['symbol']}.md").write_text(page(r), encoding="utf-8")
    (OUT / "SUPPLY_DEMAND_REPORT.md").write_text(report(recs, meta), encoding="utf-8")
    S.write(OUT / "_supply_demand.csv", [record(r) for r in sorted(recs, key=lambda r: -r["rating"]["score"])], CSV_FIELDS)
    with gzip.open(OUT / "supply_demand_latest.json.gz", "wt", encoding="utf-8") as f:
        json.dump({"meta": meta, "companies": recs}, f, ensure_ascii=False, default=str)


def symbols_of(a) -> tuple[list[str], str]:
    if a.only:
        return [s.strip().upper() for s in a.only.split(",") if s.strip()], "as asked"
    return S.new_top(a.new_top), f"the NewSkill's {a.new_top} best rated"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--new-top", type=int, default=10)
    ap.add_argument("--as-of", default=None)
    ap.add_argument("--no-model", action="store_true")
    a = ap.parse_args()
    syms, which = symbols_of(a)
    as_of = a.as_of or S.charts()[1]["meta"]["as_of"]
    cos, ctx = gather(syms, as_of)
    recs = [analyse(c, ctx, as_of, use_model=not a.no_model) for c in cos]
    meta = {"as_of": as_of, "which": which, "symbols": syms, "model": L.MODEL, "run_at": dt.datetime.now().isoformat(timespec="seconds"),
            "shp_companies": ctx["shp_companies"]}
    write(recs, meta)
    for r in sorted(recs, key=lambda r: -r["rating"]["score"]):
        print(f"[supply-demand] {r['symbol']:<12} {r['rating']['grade']:<3} {r['rating']['score']:5.1f}  volume {M.num(r['parts']['volume'])}  stake {M.num(r['parts']['stake'])}  "
              f"management {r['management'].get('kind')} ({r['management'].get('status')})  supply {M.num(r['parts']['supply'])}")
    print(f"[supply-demand] wrote {OUT / 'SUPPLY_DEMAND_REPORT.md'}")


if __name__ == "__main__":
    main()
