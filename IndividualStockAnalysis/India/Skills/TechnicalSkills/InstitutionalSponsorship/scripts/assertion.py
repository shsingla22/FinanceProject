"""
assertion.py — the check the document asks for before the rule is used: "in the daily volume and price information try to
find more than 1000 to 10,000 or more stock purchases, they are mostly big growth investors or funds. Try to verify this
assertion before implementing."

    python3 assertion.py            # a fixed random sample of the universe (VERIFY_SAMPLE companies, VERIFY_SEED)

For each company of the sample: its days of unusually large trades over the year (rules.large_lots: the average trade
LARGE_LOT× its usual size on LARGE_VOLUME× the usual volume), and the bulk and block deals of those days, which name the
buyer and the seller (their deals are fetched first where not on file). The reading model (Opus 5.5) says what kind each
client on those days is — a fund, a growth investor, a trading firm, a promoter, a company, a person — in batches of names.
Writes, in Analysis/NiftyTotalMarketAnalysis/InstitutionalSponsorshipAnalysis/:
  ASSERTION_CHECK.md, _assertion_check.json   the result; the skill's report quotes it
"""
from __future__ import annotations

import datetime as dt
import json
import random
import subprocess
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

OUT = S.ANALYSIS / "InstitutionalSponsorshipAnalysis"
STORE = OUT / "judgements" / "assertion"
BATCH = 150
VERSION = "1"
QUESTION = """
THE QUESTION
Above are the clients of bulk and block deals on the National Stock Exchange of India. For each id, say what kind the
client is: fund (mutual fund, insurer, pension fund, foreign portfolio investor, alternative investment fund, bank),
growth_investor (a well-known individual growth investor such as {investors}), trading_firm (a proprietary trader,
high-frequency trader, market maker or broker trading its own book), promoter (a company's promoter or its group), company,
person, or other. Use only the ids given.

Answer with exactly this JSON: {{"kinds": {{"C1": "fund", "C2": "trading_firm"}}}}
"""


def sample() -> list[str]:
    syms = sorted(u["symbol"] for u in S.universe())
    return sorted(random.Random(K.VERIFY_SEED).sample(syms, K.VERIFY_SAMPLE))


def classify(names: list[str], runner=None) -> dict[str, str]:
    out = {}
    for k in range(0, len(names), BATCH):
        chunk = names[k:k + BATCH]
        ids = {f"C{n}": x for n, x in enumerate(chunk, 1)}
        prompt = "CLIENTS\n" + "\n".join(f"{i}: {x}" for i, x in ids.items()) + "\n\n" + QUESTION.format(investors=", ".join(K.GROWTH_INVESTORS)).strip() + "\n"
        res = L.ask(STORE, f"batch_{k // BATCH + 1:03d}", prompt, ("kinds",), VERSION, runner=runner)
        for i, v in ((res.get("answer") or {}).get("kinds") or {}).items():
            if i in ids and v in J.KINDS:
                out[ids[i]] = v
    return out


def run(as_of: str, runner=None, fetch: bool = True) -> dict:
    syms = sample()
    missing = [s for s in syms if s not in S.deals_fetched()]
    if missing and fetch:
        subprocess.run([sys.executable, str(S.INDIA / "BulkBlockDeals" / "fetch_deals_nse.py"), "--only", ",".join(missing)], check=True)
    deals = S.deals()
    days = []
    for s in syms:
        b = S.bars(s, as_of)
        i = b.index_on(as_of) if b else None
        if i is not None:
            days += [dict(d, symbol=s) for d in R.large_lots(b, deals.get(s, []), i)]
    clients = sorted({x["client"] for d in days for x in d["deals"]})
    kinds = classify(clients, runner=runner)
    with_deal = [d for d in days if d["deals"]]
    funds = [d for d in with_deal if any(kinds.get(x["client"]) in ("fund", "growth_investor") for x in d["deals"])]
    buys = [d for d in with_deal if any(kinds.get(x["client"]) in ("fund", "growth_investor") and x["side"] == "BUY" for x in d["deals"])]
    traders = [d for d in with_deal if all(kinds.get(x["client"]) == "trading_firm" for x in d["deals"])]
    share = len(funds) / len(with_deal) if with_deal else None
    by_kind: dict[str, int] = {}
    for d in with_deal:
        for k in {kinds.get(x["client"], "unread") for x in d["deals"]}:
            by_kind[k] = by_kind.get(k, 0) + 1
    res = {"as_of": as_of, "sample": len(syms), "seed": K.VERIFY_SEED, "companies_with_days": len({d["symbol"] for d in days}), "large_lot_days": len(days),
           "with_a_deal": len(with_deal), "funds_or_investors": len(funds), "funds_or_investors_buying": len(buys), "only_trading_firms": len(traders),
           "share": share, "holds": bool(share is not None and share >= K.VERIFY_MIN), "by_kind": by_kind, "clients": len(clients),
           "clients_read": len(kinds), "model": L.MODEL,
           "examples": [{"symbol": d["symbol"], "date": d["date"], "trade_size": d["trade_size"], "usual": d["usual"],
                         "deals": [f"{x['client']} ({kinds.get(x['client'], '—')}, {x['side'].lower()} {M.num(x['quantity'])})" for x in d["deals"]]} for d in with_deal[:20]]}
    (OUT / "_assertion_check.json").write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    (OUT / "ASSERTION_CHECK.md").write_text(page(res), encoding="utf-8")
    return res


def page(r: dict) -> str:
    L_ = ["# The document's assertion on large purchases, checked", "",
          "> \"In the daily volume and price information try to find more than 1000 to 10,000 or more stock purchases, they are mostly big growth "
          "investors or funds. Try to verify this assertion before implementing.\"", "",
          f"A fixed random sample of {r['sample']} companies of the universe (seed {r['seed']}), over the year to {M.long_date(r['as_of'])}. The daily data gives "
          "each day's volume and number of trades, so the size of the average trade. A **large-lot day** is one whose average trade was "
          f"{K.LARGE_LOT:g}× the median of the 63 sessions before, on {K.LARGE_VOLUME:g}× the usual volume. NSE's bulk deals (one client, 0.5% of the shares or more "
          "in a day) and block deals (single trades of ₹10 crore or more) name who bought and sold; the reading model "
          f"({r['model']}) said what kind each client is ({r['clients_read']} of {r['clients']} names read).", ""]
    L_ += M.table(["", "Days"], [["Large-lot days", r["large_lot_days"]], ["… with a bulk or block deal that day", r["with_a_deal"]],
                                 ["… a fund or a growth investor among the clients", r["funds_or_investors"]],
                                 ["… a fund or a growth investor buying", r["funds_or_investors_buying"]],
                                 ["… only trading firms", r["only_trading_firms"]]], "lr")
    L_ += ["", "Clients on the large-lot days with a deal, by kind (days with at least one of each): " +
           ", ".join(f"{k} {v}" for k, v in sorted(r["by_kind"].items(), key=lambda kv: -kv[1])) + ".", ""]
    share = M.pct(r["share"], places=0) if r["share"] is not None else "—"
    if r["holds"]:
        L_ += [f"**The assertion holds on this sample:** on {share} of the large-lot days with a named deal, a fund or a growth investor was a client. "
               "The skill shows each company's large-lot days beside its deals; it still scores only the buying that the deals name."]
    else:
        L_ += [f"**The assertion does not hold on this sample:** on only {share} of the large-lot days with a named deal was a fund or a growth investor a "
               "client. Large trades in the daily data are not taken as institutional buying; the skill shows them, and scores only the buying the deals name."]
    L_ += ["", f"Most large-lot days had no bulk or block deal ({r['large_lot_days'] - r['with_a_deal']} of {r['large_lot_days']}): what moved on them cannot be named "
           "from the exchange's data, which is why the rule is not scored on the daily data alone.", "",
           "A fixed count of 1,000–10,000 shares is not used: 1,000 shares is ₹10 lakh at ₹1,000 a share and ₹1 lakh at ₹100, so a large trade is "
           "measured against the stock's own usual trade.", "", "## Examples", ""]
    L_ += M.table(["Company", "Day", "Average trade", "Usual", "Deals"], [[e["symbol"], M.long_date(e["date"]), M.num(e["trade_size"]), M.num(e["usual"]), "; ".join(e["deals"])]
                                                                       for e in r["examples"]], "llrrl")
    return "\n".join(L_) + "\n"


def saved() -> dict | None:
    p = OUT / "_assertion_check.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


if __name__ == "__main__":
    r = run(S.charts()[1]["meta"]["as_of"])
    print(f"[assertion] {r['large_lot_days']} large-lot days in {r['sample']} companies; {r['with_a_deal']} with a deal; {r['funds_or_investors']} with a fund or "
          f"growth investor ({M.pct(r['share'], places=0) if r['share'] is not None else '—'}); holds: {r['holds']}")
