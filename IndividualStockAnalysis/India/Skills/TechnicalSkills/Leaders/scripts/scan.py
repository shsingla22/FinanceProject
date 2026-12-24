"""
scan.py — the Leaders skill: is the stock a leader — one of the best two or three of its group, with relative strength of
80–90+, coming out of a sound base, falling least in the last correction and first back to its highs?

    python3 scan.py --new-top 10            # the NewSkill's ten best-rated companies
    python3 scan.py --only SONACOMS,ETERNAL
    python3 scan.py --only SONACOMS --no-model

The relative strength of every company of the universe is worked out from the prices (it is a rank among them all), and
every company's industry group from the EarningsGrowth scan; the reading model (Opus 5.5) judges, for the companies run,
whether each is the leader of its field or a sympathy stock (judge.py). Writes, in
Analysis/NiftyTotalMarketAnalysis/LeadersAnalysis/:
  companies/{SYMBOL}.md      relative strength and its line, the group's table, the base, the last correction, weak days,
                             then the rating
  LEADERS_REPORT.md          the companies run, side by side, and the method
  _rs.csv                    the 52-week change and RS rating of every company
  _leaders.csv, leaders_latest.json.gz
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

OUT = S.ANALYSIS / "LeadersAnalysis"
STATE_WORDS = {"breakout": "a breakout from a sound base", "forming": "a sound base, still forming", "extended": "above an older breakout, at a new high",
               "breakout_flawed": "a breakout from a base that fails a core rule", "forming_flawed": "a base forming that fails a core rule",
               "high_no_base": "a new high with no base", "none": "no base within reach", None: "—"}
VERDICT_WORDS = {"leader": "the leader of its field", "co_leader": "one of the best two or three", "follower": "a follower in the leader's space (a sympathy stock)",
                 "laggard": "a laggard", None: "not judged"}
CSV_FIELDS = ["symbol", "company", "score", "grade", "rs", "group", "base", "correction", "weak_days", "penalty", "rs_rating", "change_52w", "group_name",
              "place", "group_size", "verdict", "leader", "sinking", "sharp", "multiple", "weeks_back", "at_bottom"]


def rs_table(as_of: str) -> dict[str, dict]:
    """{symbol: {change, sessions, rating}} for every company of the universe."""
    out = {}
    for u in S.universe():
        b = S.bars(u["symbol"], as_of)
        i = b.index_on(as_of) if b else None
        if i is None:
            continue
        x, n = R.returns(b, i)
        out[u["symbol"]] = {"change": x, "sessions": n}
    everyone = [v["change"] for v in out.values() if v["change"] is not None]
    for v in out.values():
        v["rating"] = R.rs_rating(v["change"], everyone)
    S.write(OUT / "_rs.csv", [dict(v, symbol=s) for s, v in sorted(out.items())], ["symbol", "change", "sessions", "rating"])
    return out


def groups(earnings: dict[str, dict], rs: dict[str, dict]) -> dict[str, tuple[str, dict[str, dict]]]:
    """{symbol: (group name, {member: measures})}: its industry, or its broader industry when the industry has fewer than
    GROUP_MIN companies."""
    by_ind, by_broad = {}, {}
    for s, e in earnings.items():
        m = {k: e.get(k) for k, _ in K.MEASURES if k != "rs"}
        m["rs"] = (rs.get(s) or {}).get("change")
        m["company"] = e.get("company")
        by_ind.setdefault(e.get("industry") or "—", {})[s] = m
        by_broad.setdefault(e.get("broad_industry") or "—", {})[s] = m
    out = {}
    for s, e in earnings.items():
        ind = by_ind.get(e.get("industry") or "—", {})
        out[s] = (e.get("industry"), ind) if len(ind) >= K.GROUP_MIN else (e.get("broad_industry"), by_broad.get(e.get("broad_industry") or "—", {}))
    return out


def analyse(sym: str, ctx: dict, as_of: str, use_model: bool = True, runner=None) -> dict:
    b = S.bars(sym, as_of)
    i = b.index_on(as_of) if b else None
    mkt = S.market()
    rs = ctx["rs"].get(sym) or {}
    line = R.rs_line(b, mkt, i) if i is not None else {}
    gname, members = ctx["groups"].get(sym, (None, {}))
    ranked = R.group_rank(members) if members else []
    me = next((r for r in ranked if r["symbol"] == sym), None)
    pos = R.position_score(me["place"], len(ranked)) if me else None
    shown = ranked[: K.PEERS_SHOWN] + ([me] if me and me["place"] > K.PEERS_SHOWN else [])
    for r in shown:
        r["company"] = members[r["symbol"]].get("company")
    if use_model and me:
        about = {r["symbol"]: (ctx["news"].get(r["symbol"]) or {}).get("business_today") for r in shown}
        vd = J.verdict(sym, gname, shown, about, runner=runner)
    else:
        vd = {"verdict": None, "status": "not asked"}
    v_score = K.RATE_VERDICT.get(vd.get("verdict"))
    group_score = (K.GROUP_SPLIT[0] * pos + K.GROUP_SPLIT[1] * v_score) if pos is not None and v_score is not None else pos
    state = (ctx["news"].get(sym) or {}).get("high_state")
    m = ctx["market"]
    corr = R.correction(b, mkt, m["dd_from"], m["dd_to"], m["max_drawdown"], i) if i is not None else None
    wk = R.weak_days(b, mkt, i) if i is not None else {}
    bt = R.bottom(b, i) if i is not None else {}
    penalty = (K.RS_LINE_POINTS if line.get("sinking") else 0) + (K.RS_LINE_POINTS if line.get("sharp") else 0) + (K.BOTTOM_POINTS if bt.get("at_bottom") else 0)
    parts = {"rs": M.scale(rs.get("rating"), K.RATE_RS) if rs.get("rating") is not None else None, "group": group_score,
             "base": K.RATE_BASE.get(state) if state else None, "correction": (corr or {}).get("score") if (corr or {}).get("judged") else None,
             "weak_days": wk.get("score")}
    return {"symbol": sym, "company": (members.get(sym) or {}).get("company") or sym, "as_of": as_of, "close": float(b.c[i]) if i is not None else None,
            "rs": rs, "rs_line": line, "group_name": gname, "group_size": len(ranked), "group": shown, "me": me, "position_score": pos,
            "verdict": vd, "high_state": state, "correction": corr, "weak": wk, "bottom": bt, "parts": parts, "rating": R.rate(parts, penalty)}


def page(r: dict) -> str:
    rt, rs, ln, vd, c, wk, bt = r["rating"], r["rs"], r["rs_line"], r["verdict"], r["correction"], r["weak"], r["bottom"]
    L_ = [f"# {r['company']} ({r['symbol']}) — a leader or a laggard?", "",
          f"*Judged on {M.long_date(r['as_of'])}; last close ₹{M.num(r['close'], 2)}. Rating **{rt['grade']} {M.num(rt['score'])}**.*", "",
          "> Buy the leaders: the best two or three of their group on earnings, return on equity, margins, sales growth and price action, with "
          "relative strength of 80–90 or more, coming out of a sound base. Avoid sympathy stocks and stocks at the bottom.", ""]
    L_ += ["## Relative price strength", ""]
    short = f" (on {rs.get('sessions')} sessions of history)" if rs.get("sessions") and rs["sessions"] < K.RS_SESSIONS else ""
    L_ += M.table(["", ""], [["52-week price change", M.pct(rs.get("change"), True) + short],
                             ["RS rating (the share of the universe it beat, 1–99)", M.num(rs.get("rating"))],
                             ["RS line against the Nifty 500, 7 months", f"{M.pct(ln.get('change_7m'), True)}; down in {ln.get('months_down') if ln.get('months_down') is not None else '—'} of 7 months"
                              + (" — **sinking**" if ln.get("sinking") else "")],
                             ["RS line, 4 months", M.pct(ln.get("change_4m"), True) + (" — **abnormally sharp fall**" if ln.get("sharp") else "")]], "ll")
    L_ += ["", f"**Relative strength: {M.num(r['parts']['rs'])}.** The document: 87 was the average RS of the best stocks before their big run; do not buy in the 40s–60s.", ""]
    L_ += [f"## Its group: {r['group_name'] or '—'} ({r['group_size']} companies)", ""]
    if r["group"]:
        L_ += M.table(["Place", "Company", "Qtr EPS", "Annual EPS", "ROE", "Margin", "Sales", "52-week"],
                      [[g["place"], ("**" if g["symbol"] == r["symbol"] else "") + f"{g.get('company') or g['symbol']} ({g['symbol']})" + ("**" if g["symbol"] == r["symbol"] else ""),
                        J.fmt(g.get("eps_growth"), "eps_growth"), J.fmt(g.get("annual_latest"), "annual_latest"), J.fmt(g.get("roe"), "roe"), J.fmt(g.get("opm"), "opm"),
                        J.fmt(g.get("sales_growth"), "sales_growth"), J.fmt(g.get("rs"), "rs")] for g in r["group"]], "rlrrrrrr")
        L_ += ["", f"Place **{r['me']['place']} of {r['group_size']}** on the mean of its ranks on these measures: {M.num(r['position_score'])}.", ""]
    if vd.get("verdict"):
        L_ += [f"**The reading model ({vd.get('model')}): {VERDICT_WORDS[vd['verdict']]}.** Leader of the field: {vd['leader']}. Same field: {', '.join(vd['same_field']) or '—'}.", "", vd.get("why", ""), ""]
    else:
        L_ += [f"*The leader-or-follower verdict was not read ({vd.get('status')}); the group's figures alone count.*", ""]
    L_ += [f"**Among the best of its group: {M.num(r['parts']['group'])}.**", ""]
    L_ += ["## A sound base", "", f"{STATE_WORDS.get(r['high_state'])} (the ChartPattern skill's bases). **{M.num(r['parts']['base'])}.**", ""]
    L_ += ["## The last market correction", ""]
    if c and c.get("judged"):
        L_ += M.table(["", ""], [["The Nifty 500's fall", f"{M.pct(c['market_fall'])}, {M.long_date(c['from'])} → {M.long_date(c['to'])}"],
                                 ["The stock's fall in it", f"{M.pct(c['fall'])} — {M.num(c['multiple'], 1)}× the market's" + (" — **a warning (3.5× or more)**" if c["warning"] else "")],
                                 ["Back to within 5% of its high", (f"{M.long_date(c['back_on'])}, {M.num(c['weeks'], 1)} weeks after the market's low" if c["back_on"] else "not yet")]], "ll")
        L_ += ["", f"Fall {M.num(c['decline_score'])}, return {M.num(c['bounce_score'])}: **{M.num(c['score'])}.** The best growth stocks fall 1.5–2.5× the market; the leaders are the first back to their highs, the best within 3–4 weeks.", ""]
    else:
        L_ += [((c or {}).get("why") or "no correction of 8% or more in the market's last year") + ".", ""]
    L_ += ["## Strength on weak market days (last 3 months)", ""]
    L_ += [f"The Nifty 500 fell 1% or more on {wk.get('weak_days', 0)} days; the stock closed higher on {wk.get('rose', 0)} of them. "
           f"Weak weeks (down 2% or more): {wk.get('weak_weeks', 0)}, the stock up in {wk.get('rose_weeks', 0)}. **{M.num(r['parts']['weak_days'])}.**", ""]
    L_ += ["## Not at the bottom", "", f"{M.pct(bt.get('above_low'))} above its 52-week low, {M.pct(bt.get('below_high'))} under its 52-week high"
           + (" — **at the bottom: −20**." if bt.get("at_bottom") else "."), ""]
    L_ += ["## The rating", ""]
    L_ += M.table(["Part", "Weight", "Score"], [[name, f"{w}%", M.num(r["parts"].get(k)) if r["parts"].get(k) is not None else "not judged"] for k, name, w in K.WEIGHTS]
                  + [["RS line and the bottom", "taken off", f"−{rt['penalty']}"], ["**Rating**", "", f"**{rt['grade']} {M.num(rt['score'])}**"]], "lrr")
    return "\n".join(L_) + "\n"


def report(recs: list[dict], meta: dict) -> str:
    L_ = ["# Leaders — the companies run", "", f"Judged on {M.long_date(meta['as_of'])}: {len(recs)} companies ({meta['which']}). RS ratings ranked among "
          f"{meta['rs_companies']:,} companies; the leader-or-follower verdict by {L.MODEL}. The market's last correction: the Nifty 500 down "
          f"{M.pct(meta['market']['max_drawdown'])}, {M.long_date(meta['market']['dd_from'])} → {M.long_date(meta['market']['dd_to'])}.", ""]
    rs = sorted(recs, key=lambda r: -r["rating"]["score"])
    L_ += M.table(["Company", "Rating", "RS", "Group place", "Verdict", "Base", "Fall vs market", "Weeks back", "Weak days up"],
                  [[f"[{r['company']}](companies/{r['symbol']}.md)", f"{r['rating']['grade']} {M.num(r['rating']['score'])}", M.num(r["rs"].get("rating")),
                    f"{r['me']['place']} of {r['group_size']}" if r["me"] else "—", VERDICT_WORDS[r["verdict"].get("verdict")].split(" (")[0],
                    STATE_WORDS.get(r["high_state"]), f"{M.num((r['correction'] or {}).get('multiple'), 1)}×" if (r["correction"] or {}).get("judged") else "—",
                    M.num((r["correction"] or {}).get("weeks"), 1), f"{r['weak'].get('rose', 0)} of {r['weak'].get('weak_days', 0)}"] for r in rs], "lrrllllrl")
    L_ += ["", "## Method", "", "Section 16 of the document, *Leader stocks — buy the leader stocks of the industry*. Each rule and number is in "
           "`Skills/TechnicalSkills/Leaders/scripts/config.py`; how it works is in `HOW_THE_SKILL_WORKS.md`.", ""]
    L_ += [f"- **{name}** ({w}%)" for _, name, w in K.WEIGHTS] + ["- −15 for an RS line sinking 7 months, −15 for a sharp 4-month fall, −20 for a stock at the bottom."]
    return "\n".join(L_) + "\n"


def record(r: dict) -> dict:
    c = r["correction"] or {}
    return {"symbol": r["symbol"], "company": r["company"], "score": round(r["rating"]["score"], 2), "grade": r["rating"]["grade"],
            **{k: r["parts"].get(k) for k in ("rs", "group", "base", "correction", "weak_days")}, "penalty": r["rating"]["penalty"],
            "rs_rating": r["rs"].get("rating"), "change_52w": r["rs"].get("change"), "group_name": r["group_name"], "place": (r["me"] or {}).get("place"),
            "group_size": r["group_size"], "verdict": r["verdict"].get("verdict"), "leader": r["verdict"].get("leader"), "sinking": r["rs_line"].get("sinking"),
            "sharp": r["rs_line"].get("sharp"), "multiple": c.get("multiple"), "weeks_back": c.get("weeks"), "at_bottom": r["bottom"].get("at_bottom")}


def write(recs: list[dict], meta: dict) -> None:
    (OUT / "companies").mkdir(parents=True, exist_ok=True)
    for r in recs:
        (OUT / "companies" / f"{r['symbol']}.md").write_text(page(r), encoding="utf-8")
    (OUT / "LEADERS_REPORT.md").write_text(report(recs, meta), encoding="utf-8")
    S.write(OUT / "_leaders.csv", [record(r) for r in sorted(recs, key=lambda r: -r["rating"]["score"])], CSV_FIELDS)
    with gzip.open(OUT / "leaders_latest.json.gz", "wt", encoding="utf-8") as f:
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
    charts, cmeta = S.charts()
    as_of = a.as_of or cmeta["meta"]["as_of"]
    earnings, _ = S.earnings()
    news, _ = S.new_skill()
    rs = rs_table(as_of)
    market = next(m for m in cmeta["market"] if m["index"] == S.MARKET_INDEX)
    ctx = {"rs": rs, "groups": groups(earnings, rs), "news": news, "market": market}
    recs = [analyse(s, ctx, as_of, use_model=not a.no_model) for s in syms]
    meta = {"as_of": as_of, "which": which, "symbols": syms, "model": L.MODEL, "run_at": dt.datetime.now().isoformat(timespec="seconds"),
            "rs_companies": sum(1 for v in rs.values() if v["rating"] is not None), "market": market}
    write(recs, meta)
    for r in sorted(recs, key=lambda r: -r["rating"]["score"]):
        print(f"[leaders] {r['symbol']:<12} {r['rating']['grade']:<3} {r['rating']['score']:5.1f}  RS {r['rs'].get('rating')}  place {(r['me'] or {}).get('place')}/{r['group_size']}  "
              f"verdict {r['verdict'].get('verdict')} ({r['verdict'].get('status')})  base {r['high_state']}  corr {M.num((r['correction'] or {}).get('multiple'), 1)}")
    print(f"[leaders] wrote {OUT / 'LEADERS_REPORT.md'}")


if __name__ == "__main__":
    main()
