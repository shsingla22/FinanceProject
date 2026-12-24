"""
scan.py — the InstitutionalSponsorship skill: are the big growth investors and the institutions buying — over twelve months,
in the latest quarter and in the daily data — without the stock being over-owned?

    python3 scan.py --new-top 10            # the NewSkill's ten best-rated companies
    python3 scan.py --only SONACOMS,ETERNAL
    python3 scan.py --only SONACOMS --no-model

Reads the shareholding patterns (ShareholdingPattern/NSE, fetch_shareholding_nse.py), the bulk and block deals
(BulkBlockDeals/NSE, fetch_deals_nse.py), the prices (each day's volume and number of trades) and the filings (rights
issues). The reading model (Opus 5.5) says what kind each named shareholder and deal client is and which are the growth
investors the document names (judge.py). Writes, in Analysis/NiftyTotalMarketAnalysis/InstitutionalSponsorshipAnalysis/:
  companies/{SYMBOL}.md        the quarterly trend, the latest quarter, the growth investors, new positions, the deals and the
                               days of large trades, rights issues, over-ownership, then the rating
  INSTITUTIONAL_SPONSORSHIP_REPORT.md   the companies run, side by side; the check of the document's assertion on large
                               purchases; the method
  _institutional.csv, institutional_latest.json.gz
"""
from __future__ import annotations

import argparse
import datetime as dt
import gzip
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "common"))
sys.path.insert(0, str(HERE))
import llm as L               # noqa: E402
import md as M                # noqa: E402
import stocks as S            # noqa: E402

import assertion as A        # noqa: E402
import config as K           # noqa: E402
import judge as J            # noqa: E402
import rules as R            # noqa: E402

OUT = S.ANALYSIS / "InstitutionalSponsorshipAnalysis"
BY_NAME = {"Ashish Kacholia": r"kacholia", "Mukul Mahavir Agarwal": r"mukul (mahavir )?agrawal|mukul (mahavir )?agarwal", "Dolly Khanna": r"dolly khanna",
           "Vijay Kedia": r"vijay kishanlal kedia|vijay kedia|kedia securities", "3P India Fund (Prashant Jain)": r"\b3p india",
           "Ashish Dhawan": r"ashish dhawan", "Stallion Asset": r"stallion asset", "Vanaja Sundar Iyer": r"vanaja sundar iyer",
           "Madhusudan Kela": r"madhusudan (murlidhar )?kela", "Niveshaay": r"niveshaay", "Carnelian": r"carnelian", "Ajay Agarwal": r"\bajay agarwal\b"}
STATUS_WORDS = {"new": "new position", "increased": "increased 30%+", "held": "held", "reduced": "reduced", "exited": "exited", None: "—"}
CSV_FIELDS = ["symbol", "company", "score", "grade", "trend", "latest", "investors", "buying", "new_positions", "penalty", "institutions_pct",
              "change_12m", "latest_change", "material", "growth_investors", "new_holders", "large_lot_days", "over_owned"]


def by_name(ids: dict[str, str]) -> list[dict]:
    """The listed investors whose names appear, spelled out, among the names (a check beside the model's)."""
    out = []
    for inv, rx in BY_NAME.items():
        names = [n for n in ids.values() if re.search(rx, n, re.I)]
        if names:
            out.append({"investor": inv, "names": names, "how": "by name", "note": ""})
    return out


def fallback_kinds(shp: dict | None) -> dict[str, str]:
    out = {}
    for q in (shp or {}).get("quarters", [])[: K.TREND_QUARTERS]:
        for h in shp["holders"].get(q, []):
            if h["category"] in R.FUND_CATEGORIES:
                out[h["name"]] = "fund"
    return out


def analyse(sym: str, ctx: dict, as_of: str, use_model: bool = True, runner=None) -> dict:
    shp = ctx["shp"].get(sym)
    deals = ctx["deals"].get(sym, [])
    since = (dt.date.fromisoformat(as_of) - dt.timedelta(days=K.DEALS_DAYS)).isoformat()
    deals_year = [d for d in deals if since <= d["date"] <= as_of]
    rows = R.series(shp)
    tr, lt, ch = R.trend(rows), R.latest(rows), R.named_changes(shp)
    if use_model:
        jd = J.judge(ctx["names"].get(sym, sym), sym, shp, deals_year, since, runner=runner)
    else:
        jd = {"kinds": {}, "investors": [], "status": "not asked", "ids": J.names_of(shp, deals_year, since)}
    kinds = dict(fallback_kinds(shp), **jd["kinds"])
    found = {x["investor"]: x for x in jd["investors"]}
    for x in by_name(jd["ids"]):                      # spelled out by name: added if the model did not name it
        if x["investor"] in found:
            found[x["investor"]]["names"] = sorted(set(found[x["investor"]]["names"]) | set(x["names"]))
        else:
            found[x["investor"]] = x
        for n in x["names"]:
            kinds[n] = "growth_investor"
    investors = []
    for inv, x in found.items():
        q = R.holding_by_quarter(shp, x["names"])
        ds = [d for d in deals_year if d["client"] in x["names"]]
        investors.append(dict(x, quarters=q, deals=ds, status=R.investor_status(q, ds)))
    b = S.bars(sym, as_of)
    i = b.index_on(as_of) if b else None
    lots = R.large_lots(b, deals, i) if i is not None else []
    for d in lots:
        for x in d["deals"]:
            x["client_kind"] = kinds.get(x["client"])
    buying = R.net_buying(deals_year, kinds, since)
    new_named = [h for h in ch["new"] + ch["up"] if (kinds.get(h["name"]) in ("fund", "growth_investor") or h["category"] in R.FUND_CATEGORIES)
                 and not R.passive(h["name"])]
    rights = [f for f in ctx["filings"].get(sym, []) if since <= f["date"] <= as_of and any(w in (f.get("category", "") + " " + f.get("headline", "")).lower() for w in K.RIGHTS_SUBJECTS)]
    inst = rows[-1]["institutions_pct"] if rows else None
    ov = R.over_owned(inst, ctx["everyone_inst"])
    parts = {"trend": tr.get("score"), "latest": lt.get("score"), "investors": R.investors_score([x["status"] for x in investors]),
             "buying": buying["score"], "new_positions": M.scale(len(new_named), K.RATE_NEW_POSITIONS) if ch["quarters"] else None}
    return {"symbol": sym, "company": ctx["names"].get(sym, sym), "as_of": as_of, "rows": rows, "trend": tr, "latest": lt, "changes": ch,
            "investors": sorted(investors, key=lambda x: K.GROWTH_INVESTORS.index(x["investor"])), "kinds": kinds, "judge": {k: v for k, v in jd.items() if k != "kinds"},
            "deals": deals_year, "large_lots": lots, "buying": buying, "new_named": new_named, "rights": rights, "over": ov, "parts": parts,
            "rating": R.rate(parts, ov["points"])}


def verification(recs: list[dict]) -> dict:
    """The document's assertion — large purchases in the daily data are mostly big growth investors or funds — against
    the deals NSE names: of the large-lot days that had a deal, how many had a fund's or a growth investor's."""
    days = [d for r in recs for d in r["large_lots"]]
    with_deal = [d for d in days if d["deals"]]
    funds = [d for d in with_deal if any(x.get("client_kind") in ("fund", "growth_investor") for x in d["deals"])]
    traders = [d for d in with_deal if all(x.get("client_kind") == "trading_firm" for x in d["deals"])]
    share = len(funds) / len(with_deal) if with_deal else None
    return {"large_lot_days": len(days), "with_a_deal": len(with_deal), "funds_or_investors": len(funds), "only_trading_firms": len(traders),
            "share": share, "holds": bool(share is not None and share >= K.VERIFY_MIN)}


def page(r: dict) -> str:
    rt, tr, lt, ch, ov = r["rating"], r["trend"], r["latest"], r["changes"], r["over"]
    L_ = [f"# {r['company']} ({r['symbol']}) — institutional sponsorship", "",
          f"*Judged on {M.long_date(r['as_of'])}, on the shareholding patterns to {M.long_date(r['rows'][-1]['quarter']) if r['rows'] else '—'}. "
          f"Rating **{rt['grade']} {M.num(rt['score'])}**.*", "",
          "> It takes big demand to push a price up. Look for the purchases of big growth investors and institutions — new positions and stakes up "
          "30% or more in the latest quarter, a rising trend over twelve months — but beware a stock the institutions already over-own.", ""]
    L_ += ["## Twelve months of institutional ownership", ""]
    if r["rows"]:
        L_ += M.table(["Holder"] + [M.long_date(x["quarter"]) for x in r["rows"]],
                      [[name] + [M.pct(x[k]["pct"], places=2) for x in r["rows"]] for k, name in R.LINES if k != "ShareholdingPattern"]
                      + [["**Institutions (FII + DII)**"] + [f"**{M.pct(x['institutions_pct'], places=2)}**" for x in r["rows"]],
                         ["All shares"] + [M.shares(x["ShareholdingPattern"]["shares"]) for x in r["rows"]]], "l" + "r" * len(r["rows"]))
        L_ += ["", f"**{(tr.get('kind') or '—').capitalize()}**: {M.pct(tr.get('change'), True, 2)} of all shares from {M.long_date(tr.get('from'))} to "
               f"{M.long_date(tr.get('to'))}, up in {tr.get('steps_up')} of {tr.get('steps')} quarters. **{M.num(r['parts']['trend'])}.**", ""]
    else:
        L_ += ["No shareholding pattern on file.", ""]
    L_ += ["## The latest quarter", ""]
    if lt.get("score") is not None:
        L_ += M.table(["In shares held", "Change"], [["Foreign institutions", M.pct(lt["fii"], True) + (" — **material**" if lt["fii_material"] else "")],
                                                     ["Domestic institutions", M.pct(lt["dii"], True) + (" — **material**" if lt["dii_material"] else "")],
                                                     ["Both", M.pct(lt["both"], True) + (" — **material**" if lt["material"] else "")]], "lr")
        L_ += ["", f"{M.long_date(lt['from'])} → {M.long_date(lt['to'])}. The document: material is 30% more than the quarter before. **{M.num(r['parts']['latest'])}.**", ""]
    L_ += ["## The growth investors", ""]
    if r["investors"]:
        rows = []
        for x in r["investors"]:
            q = x["quarters"]
            rows.append([x["investor"], "; ".join(x["names"]), x["how"]] + [M.pct(z["pct"], places=2) if z["shares"] else "under 1% / none" for z in q[-2:]]
                        + [STATUS_WORDS[x["status"]], len(x["deals"])])
        L_ += M.table(["Investor", "As named", "How", "Quarter before", "Latest", "Status", "Deals"], rows, "lllrrlr")
        L_ += [""] + [f"- {x['investor']}: {x['note']}" for x in r["investors"] if x.get("note")] + [""]
    else:
        L_ += ["None of the listed growth investors is among the named shareholders (those over 1%) or the deal clients of the year.", ""]
    L_ += [f"**{M.num(r['parts']['investors'])}.** Holdings under 1% are not named in a shareholding pattern, so a smaller position is not seen here.", ""]
    L_ += ["## New positions and stakes raised in the latest quarter", ""]
    if ch["quarters"]:
        rows = [[h["name"], h["category"], ("passive (index fund or ETF)" if R.passive(h["name"]) else r["kinds"].get(h["name"], "—")), M.pct(h["pct"], places=2),
                 "new" if h in ch["new"] else M.pct(h.get("change"), True)] for h in ch["new"] + ch["up"]]
        L_ += (M.table(["Holder", "Category", "Kind", "Now", "Change"], rows, "lllrr") if rows else ["None among the named holders."])
        if ch["gone"]:
            L_ += ["", "Gone from the named holders: " + "; ".join(f"{h['name']} ({M.pct(h['pct'], places=2)})" for h in ch["gone"]) + "."]
        L_ += ["", f"Funds and growth investors new or up 30%+, leaving out index funds and ETFs (they buy because the stock entered an index, not on a "
               f"view): {len(r['new_named'])}. Holders that left the named list may only have fallen under 1%. **{M.num(r['parts']['new_positions'])}.**", ""]
    L_ += ["## Big buyers in the daily data", ""]
    if r["deals"]:
        L_ += M.table(["Date", "Deal", "Client", "Kind", "Side", "Shares", "Price"],
                      [[M.long_date(d["date"]), d["kind"], d["client"], r["kinds"].get(d["client"], "—"), d["side"], M.num(d["quantity"]), M.num(d["price"], 2)] for d in r["deals"][-25:]], "lllllrr")
        bu = r["buying"]
        L_ += ["", f"Funds and growth investors bought {M.num(bu['bought'])} and sold {M.num(bu['sold'])} shares in the deals of the year: "
               f"net {M.pct(bu['net'], True) if bu['net'] is not None else '—'}. **{M.num(r['parts']['buying']) if r['parts']['buying'] is not None else 'not judged'}.**", ""]
    else:
        L_ += ["No bulk or block deal in the year.", ""]
    L_ += [f"Days of unusually large trades (the average trade {K.LARGE_LOT:g}× its usual size on {K.LARGE_VOLUME:g}× the usual volume): {len(r['large_lots'])}.", ""]
    if r["large_lots"]:
        L_ += M.table(["Date", "Average trade", "Usual", "Volume", "Move", "Deals that day"],
                      [[M.long_date(d["date"]), M.num(d["trade_size"]), M.num(d["usual"]), f"{M.num(d['volume_vs'], 1)}×", M.pct(d["move"], True),
                        "; ".join(f"{x['client']} ({x.get('client_kind') or '—'}, {x['side'].lower()})" for x in d["deals"]) or "none"] for d in r["large_lots"][-15:]], "lrrrrl")
        L_ += [""]
    L_ += ["## Rights issues (the year)", ""]
    L_ += (["- " + f"{M.long_date(f['date'])}: {M.clip(f['headline'] or f['category'], 200)}" for f in r["rights"]] or ["None."]) + [""]
    L_ += ["## Over-owned?", "", f"Institutions hold {M.pct(ov['pct'], places=1)} of the shares — more than at {M.pct(ov['rank'], places=1)} of the companies on file"
           + (f": **{ov['kind']}, −{ov['points']}**." if ov["kind"] else "."), ""]
    L_ += ["## The rating", ""]
    L_ += M.table(["Part", "Weight", "Score"], [[name, f"{w}%", M.num(r["parts"].get(k)) if r["parts"].get(k) is not None else "not judged"] for k, name, w in K.WEIGHTS]
                  + [["Over-ownership", "taken off", f"−{rt['penalty']}"], ["**Rating**", "", f"**{rt['grade']} {M.num(rt['score'])}**"]], "lrr")
    j = r["judge"]
    L_ += ["", f"*Names read by {j.get('model') or '—'} ({j.get('status')}); the listed investors are also looked for by their names spelled out.*"]
    return "\n".join(L_) + "\n"


def report(recs: list[dict], meta: dict) -> str:
    v = meta["verification"]
    L_ = ["# Institutional sponsorship — the companies run", "", f"Judged on {M.long_date(meta['as_of'])}: {len(recs)} companies ({meta['which']}). "
          f"Institutional ownership ranked against {meta['inst_companies']:,} companies with a shareholding pattern on file; names read by {L.MODEL}.", ""]
    rs = sorted(recs, key=lambda r: -r["rating"]["score"])
    L_ += M.table(["Company", "Rating", "Institutions", "12 months", "Latest quarter", "Growth investors", "New/raised funds", "Large-lot days", "Over-owned"],
                  [[f"[{r['company']}](companies/{r['symbol']}.md)", f"{r['rating']['grade']} {M.num(r['rating']['score'])}", M.pct(r["over"]["pct"]),
                    f"{r['trend'].get('kind') or '—'} ({M.pct(r['trend'].get('change'), True, 2)})", M.pct(r["latest"].get("both"), True),
                    "; ".join(f"{x['investor']} ({STATUS_WORDS[x['status']]})" for x in r["investors"]) or "—", len(r["new_named"]), len(r["large_lots"]),
                    r["over"]["kind"] or "—"] for r in rs], "lrrlrllrl")
    L_ += ["", "## The document's assertion on large purchases, checked", "",
           "\"In the daily volume and price information try to find more than 1000 to 10,000 or more stock purchases, they are mostly big growth "
           "investors or funds. Try to verify this assertion before implementing.\"", "",
           f"The daily data gives each day's volume and number of trades, so the average size of a trade. Over the year, the companies run had "
           f"**{v['large_lot_days']} days** whose average trade was {K.LARGE_LOT:g}× its usual size on {K.LARGE_VOLUME:g}× the usual volume. "
           f"{v['with_a_deal']} of them had a bulk or block deal naming the buyer or seller; on **{v['funds_or_investors']}** of those a fund or a growth investor "
           f"was in the deal, and on {v['only_trading_firms']} only trading firms were."]
    L_ += ["", (f"**The assertion holds on this sample** ({M.pct(v['share'], places=0)} of the large-lot days with a deal had a fund or a growth investor): the "
                "large-lot days are shown on each page beside the deals of the day." if v["holds"] else
                f"**The assertion does not hold on this sample** ({M.pct(v['share'], places=0) if v['share'] is not None else 'no'} of the large-lot days with a deal had a fund or a "
                "growth investor): large trades alone are not taken as institutional buying, and the score counts only the buying that the deals name.")]
    big = meta.get("assertion")
    if big:
        L_ += ["", f"**On the wider sample** ({big['sample']} companies drawn at random, [ASSERTION_CHECK.md](ASSERTION_CHECK.md)): {big['large_lot_days']} large-lot days, "
               f"{big['with_a_deal']} with a named deal, a fund or growth investor in {big['funds_or_investors']} of them "
               f"({M.pct(big['share'], places=0) if big['share'] is not None else '—'}) — the assertion **{'holds' if big['holds'] else 'does not hold'}** there."]
    L_ += ["", "Either way the score counts only the buying the deals name; the large-lot days are shown on each page for what they are.",
           "", "A fixed count of 1,000–10,000 shares is not used: a trade of 1,000 shares is ₹10 lakh at ₹1,000 a share and ₹1 lakh at ₹100, so a "
           "large trade is measured against the stock's own usual trade.", ""]
    L_ += ["## Method", "", "Section 17 of the document, *Institutional Sponsorship*. Each rule and number is in "
           "`Skills/TechnicalSkills/InstitutionalSponsorship/scripts/config.py`; how it works is in `HOW_THE_SKILL_WORKS.md`.", ""]
    L_ += [f"- **{name}** ({w}%)" for _, name, w in K.WEIGHTS] + ["- −20 when over-owned (institutions above 90% of companies, or half the shares), −10 when crowded (above 80%)."]
    return "\n".join(L_) + "\n"


def record(r: dict) -> dict:
    return {"symbol": r["symbol"], "company": r["company"], "score": round(r["rating"]["score"], 2), "grade": r["rating"]["grade"],
            **{k: r["parts"].get(k) for k in ("trend", "latest", "investors", "buying", "new_positions")}, "penalty": r["rating"]["penalty"],
            "institutions_pct": r["over"]["pct"], "change_12m": r["trend"].get("change"), "latest_change": r["latest"].get("both"),
            "material": r["latest"].get("material"), "growth_investors": "; ".join(f"{x['investor']}:{x['status']}" for x in r["investors"]),
            "new_holders": len(r["new_named"]), "large_lot_days": len(r["large_lots"]), "over_owned": r["over"]["kind"]}


def write(recs: list[dict], meta: dict) -> None:
    (OUT / "companies").mkdir(parents=True, exist_ok=True)
    for r in recs:
        (OUT / "companies" / f"{r['symbol']}.md").write_text(page(r), encoding="utf-8")
    (OUT / "INSTITUTIONAL_SPONSORSHIP_REPORT.md").write_text(report(recs, meta), encoding="utf-8")
    S.write(OUT / "_institutional.csv", [record(r) for r in sorted(recs, key=lambda r: -r["rating"]["score"])], CSV_FIELDS)
    with gzip.open(OUT / "institutional_latest.json.gz", "wt", encoding="utf-8") as f:
        json.dump({"meta": meta, "companies": recs}, f, ensure_ascii=False, default=str)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default="")
    ap.add_argument("--new-top", type=int, default=10)
    ap.add_argument("--as-of", default=None)
    ap.add_argument("--no-model", action="store_true")
    a = ap.parse_args()
    syms = [s.strip().upper() for s in a.only.split(",") if s.strip()] or S.new_top(a.new_top)
    which = "as asked" if a.only else f"the NewSkill's {a.new_top} best rated"
    as_of = a.as_of or S.charts()[1]["meta"]["as_of"]
    shp = S.shareholding()
    missing = [s for s in syms if s not in S.deals_fetched()]
    if missing:
        print(f"[institutional] no deals asked for {', '.join(missing)}: run BulkBlockDeals/fetch_deals_nse.py --only {','.join(missing)}", flush=True)
    everyone = []
    for d in shp.values():
        rows = R.series(d, 1)
        if rows:
            everyone.append(rows[-1]["institutions_pct"])
    ctx = {"shp": shp, "deals": S.deals(), "filings": S.filings(), "names": {u["symbol"]: u["company"] for u in S.universe()}, "everyone_inst": everyone}
    news, _ = S.new_skill()
    ctx["names"].update({s: n["company"] for s, n in news.items()})
    recs = [analyse(s, ctx, as_of, use_model=not a.no_model) for s in syms]
    meta = {"as_of": as_of, "which": which, "symbols": syms, "model": L.MODEL, "run_at": dt.datetime.now().isoformat(timespec="seconds"),
            "inst_companies": len(everyone), "verification": verification(recs), "assertion": A.saved()}
    write(recs, meta)
    for r in sorted(recs, key=lambda r: -r["rating"]["score"]):
        print(f"[institutional] {r['symbol']:<12} {r['rating']['grade']:<3} {r['rating']['score']:5.1f}  trend {r['trend'].get('kind')}  latest {M.pct(r['latest'].get('both'), True)}  "
              f"investors {[x['investor'] + ':' + str(x['status']) for x in r['investors']]}  lots {len(r['large_lots'])}  over {r['over']['kind']}  ({r['judge'].get('status')})")
    print(f"[institutional] assertion check: {meta['verification']}")
    print(f"[institutional] wrote {OUT / 'INSTITUTIONAL_SPONSORSHIP_REPORT.md'}")


if __name__ == "__main__":
    main()
