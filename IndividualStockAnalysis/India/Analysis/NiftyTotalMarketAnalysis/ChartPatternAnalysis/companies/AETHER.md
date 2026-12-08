# AETHER — Aether Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-25 over the pivot ₹1,717.00 on volume +505.4% vs normal; last close ₹1,878.90, +9.4% from the pivot.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/AETHER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +108.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,878.90 | ₹1,945.50 | ₹800.45 | 3.4% | ₹1,672.87 | ₹1,528.56 | 439,195 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,717.00 | 2026-08-28 | ₹1,717.00 |
| low −10% | 2026-09-16 | ₹1,552.70 |
| Pivot | 2026-08-28 | ₹1,717.00 |
| Breakout | 2026-09-25 | ₹1,767.00 |
| Last close | 2026-12-07 | ₹1,878.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 136.4% from ₹726.45 (2025-09-19) to ₹1,717.00 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.8%, 5.8%, 6.3%, 7.8%, 10.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 61.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-08-28 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.6% from the base's high ₹1,717.00 to its low ₹1,552.70 (2026-09-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +70.4% from the double bottom pivot ₹1,007.70 (breakout 2026-03-06) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +505.4% against the 50-day average on 2026-09-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,767.00, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-08-28 over the pivot ₹1,696.10 on volume +2.3% vs normal; last close ₹1,878.90, +10.8% from the pivot | no | second length, market new lows, breakout volume |
| Base on top of base | 2026-07-09 | Breakout on 2026-07-31 over the pivot ₹1,538.50 on volume +509.9% vs normal; last close ₹1,878.90, +22.1% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Flat base | 2026-05-04 | Breakout on 2026-06-24 over the pivot ₹1,275.10 on volume +695.6% vs normal; last close ₹1,878.90, +47.4% from the pivot | no | flat depth |
| Cup with handle | 2026-03-24 | Breakout on 2026-05-04 over the pivot ₹1,223.40 on volume +283.2% vs normal; last close ₹1,878.90, +53.6% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2026-03-24 | Breakout on 2026-05-04 over the pivot ₹1,250.00 on volume +283.2% vs normal; last close ₹1,878.90, +50.3% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| Base on top of base | 2026-02-02 | Breakout on 2026-03-20 over the pivot ₹1,083.60 on volume +465.8% vs normal; last close ₹1,878.90, +73.4% from the pivot (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-02-03 | Breakout on 2026-03-06 over the pivot ₹1,007.70 on volume +189.5% vs normal; last close ₹1,878.90, +86.5% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-01-06 | Breakout on 2026-02-02 over the pivot ₹1,021.75 on volume +199.8% vs normal; last close ₹1,878.90, +83.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length |
| Flat base | 2025-11-21 | Breakout on 2026-01-02 over the pivot ₹931.00 on volume +173.4% vs normal; last close ₹1,878.90, +101.8% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-01 over the pivot ₹887.80 on volume +38.7% vs normal; last close ₹1,878.90, +111.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
