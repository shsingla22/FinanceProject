# FMGOETZE — FEDERAL-MOGUL GOETZE (IND

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 49 sessions; pivot ₹491.95 is 12.0% above the last close ₹439.10.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/FMGOETZE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,063). It ranks 1,063 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -10.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹439.10 | ₹641.10 | ₹358.00 | 31.5% | ₹441.56 | ₹459.59 | 111,103 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2026-10-26 | ₹417.05 |
| base high ₹491.95 | 2026-11-12 | ₹491.95 |
| Pivot | 2026-11-12 | ₹491.95 |
| Last close | 2026-12-07 | ₹439.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.4% under the year's high ₹641.10 (2026-08-31) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.3% from ₹358.00 (2026-03-23) to ₹484.45 (2026-09-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 12.1%, 8.2%, 8.9%, 2.9%, 5.4%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 66.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 49 sessions (9.8 weeks) from 2026-09-25 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.2% from the base's high ₹491.95 to its low ₹417.05 (2026-10-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +5.6% from the cup with handle pivot ₹458.60 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-15 | Breakout on 2026-08-25 over the pivot ₹501.05 on volume +38646.1% vs normal; last close ₹439.10, -12.4% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Base on top of base | 2026-04-29 | Breakout on 2026-08-25 over the pivot ₹503.50 on volume +38646.1% vs normal; last close ₹439.10, -12.8% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-15 over the pivot ₹485.60 on volume +499.7% vs normal; last close ₹439.10, -9.6% from the pivot | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-04-29 | Breakout on 2026-06-22 over the pivot ₹472.50 on volume +212.3% vs normal; last close ₹439.10, -7.1% from the pivot | no | clear uptrend, vs market, base length |
| Cup with handle | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹458.60 on volume +47.3% vs normal; last close ₹439.10, -4.3% from the pivot | no | clear uptrend, base length |
| Ascending base | 2026-03-11 | Breakout on 2026-04-01 over the pivot ₹415.00 on volume +19.1% vs normal; last close ₹439.10, +5.8% from the pivot | no | clear uptrend, three pullbacks, higher lows, breakout volume |
| Double bottom | 2026-01-02 | Breakout on 2026-02-10 over the pivot ₹465.00 on volume +172.8% vs normal; last close ₹439.10, -5.6% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
