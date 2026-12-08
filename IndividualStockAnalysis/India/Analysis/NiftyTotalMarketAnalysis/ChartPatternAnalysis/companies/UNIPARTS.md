# UNIPARTS — UNIPARTS INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-07-29 over the pivot ₹722.70 on volume +70.3% vs normal; last close ₹731.75, +1.3% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/UNIPARTS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 931). It ranks 931 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +47.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹731.75 | ₹915.95 | ₹399.80 | 20.1% | ₹722.34 | ₹734.92 | 106,122 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-07-08 | ₹638.85 |
| base high ₹722.70 | 2026-07-13 | ₹722.70 |
| Pivot | 2026-07-13 | ₹722.70 |
| Breakout | 2026-07-29 | ₹725.05 |
| Last close | 2026-12-07 | ₹731.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 110.7% from ₹335.00 (2025-08-08) to ₹705.80 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 7.5%, 5.7%, 10.2%, 7.5%, 6.2%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 27 sessions (5.4 weeks) from 2026-06-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.6% from the base's high ₹722.70 to its low ₹638.85 (2026-07-08) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +70.3% against the 50-day average on 2026-07-29 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹725.05, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-11-05 | Handle forming for 14 sessions; pivot ₹769.00 is 5.1% above the last close ₹731.75 | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-11-05 | Right side of the W forming for 22 sessions; pivot ₹769.00 is 5.1% above the last close ₹731.75 | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹783.45 is 7.1% above the last close ₹731.75 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-10 | Breakout on 2026-08-28 over the pivot ₹844.90 on volume +151.9% vs normal; last close ₹731.75, -13.4% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Ascending base | 2026-05-08 | Breakout on 2026-07-29 over the pivot ₹705.80 on volume +70.3% vs normal; last close ₹731.75, +3.7% from the pivot | no | three pullbacks, market pullbacks |
| Ascending base | 2026-03-06 | Breakout on 2026-04-07 over the pivot ₹476.50 on volume +54.8% vs normal; last close ₹731.75, +53.6% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks |
| Ascending base | 2025-07-04 | Breakout on 2026-02-04 over the pivot ₹496.00 on volume +0.4% vs normal; last close ₹731.75, +47.5% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
