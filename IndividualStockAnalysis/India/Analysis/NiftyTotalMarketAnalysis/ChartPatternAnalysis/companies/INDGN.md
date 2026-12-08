# INDGN — Indegene Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-12 over the pivot ₹638.00 on volume +564.5% vs normal; last close ₹707.65, +10.9% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/INDGN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +34.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹707.65 | ₹710.00 | ₹414.00 | 0.3% | ₹634.33 | ₹574.43 | 740,109 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-09-16 | ₹559.00 |
| base high ₹638.00 | 2026-11-02 | ₹638.00 |
| Pivot | 2026-11-02 | ₹638.00 |
| Breakout | 2026-11-12 | ₹666.05 |
| Last close | 2026-12-07 | ₹707.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.7% from ₹414.00 (2026-03-23) to ₹615.50 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 7.0%, 5.4%, 5.6%, 7.8%, 6.1%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 31.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 50 sessions (10.0 weeks) from 2026-08-31 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.4% from the base's high ₹638.00 to its low ₹559.00 (2026-09-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +20.3% from the double bottom pivot ₹511.75 (breakout 2026-05-04) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +564.5% against the 50-day average on 2026-11-12 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹666.05, +4.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-12 | Breakout on 2026-12-03 over the pivot ₹678.90 on volume +81.3% vs normal; last close ₹707.65, +4.2% from the pivot | no | second length, market new lows |
| Cup with handle | 2026-09-29 | Breakout on 2026-11-12 over the pivot ₹638.00 on volume +564.5% vs normal; last close ₹707.65, +10.9% from the pivot | no | depth, vs market, rounded, base length |
| Ascending base | 2026-06-23 | Breakout on 2026-11-12 over the pivot ₹627.00 on volume +564.5% vs normal; last close ₹707.65, +12.9% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-08-10 | Breakout on 2026-08-31 over the pivot ₹587.15 on volume +712.6% vs normal; last close ₹707.65, +20.5% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-05-05 | Breakout on 2026-08-10 over the pivot ₹567.80 on volume +236.1% vs normal; last close ₹707.65, +24.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-05-05 | Breakout on 2026-07-29 over the pivot ₹523.05 on volume -4.1% vs normal; last close ₹707.65, +35.3% from the pivot | no | clear uptrend, depth, vs market, upper half, above 10wk, breakout volume |
| Double bottom | 2026-06-23 | Breakout on 2026-07-29 over the pivot ₹523.05 on volume -4.1% vs normal; last close ₹707.65, +35.3% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Double bottom | 2025-12-22 | Breakout on 2026-05-04 over the pivot ₹511.75 on volume +172.1% vs normal; last close ₹707.65, +38.3% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, handle length, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
