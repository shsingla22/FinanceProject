# LXCHEM — Laxmi Organic Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹169.35 is 10.7% above the last close ₹153.02.** Does not qualify — fails clear uptrend, flat length, sideways.

![weekly chart with the general market](../charts/LXCHEM.png)

**The market around it.** It ranks 833 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -16.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹153.02 | ₹203.80 | ₹107.60 | 24.9% | ₹159.05 | ₹164.85 | 995,991 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹169.35 | 2026-11-05 | ₹169.35 |
| low −12% | 2026-11-23 | ₹148.35 |
| Pivot | 2026-11-05 | ₹169.35 |
| Last close | 2026-12-07 | ₹153.02 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.3% under the year's high ₹204.86 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.4% from ₹107.60 (2026-03-30) to ₹169.35 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.7%, 7.0%, 6.5%, 4.6%, 5.3%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.4% from the base's high ₹169.35 to its low ₹148.35 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.4% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +3.6% from the double bottom pivot ₹163.50 (breakout 2026-06-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-29 | Second base forming for 90 sessions; pivot ₹203.80 is 33.2% above the last close ₹153.02 | no | clear uptrend, short advance, on top |
| Cup with handle | 2026-07-29 | Breakout on 2026-09-23 over the pivot ₹186.00 on volume +114.6% vs normal; last close ₹153.02, -17.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-07-29 | Breakout on 2026-09-23 over the pivot ₹186.00 on volume +114.6% vs normal; last close ₹153.02, -17.7% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-06-03 | Breakout on 2026-07-20 over the pivot ₹176.00 on volume +116.6% vs normal; last close ₹153.02, -13.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Double bottom | 2026-06-03 | Breakout on 2026-07-16 over the pivot ₹169.80 on volume -4.2% vs normal; last close ₹153.02, -9.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-05-08 | Breakout on 2026-06-03 over the pivot ₹163.50 on volume +4723.4% vs normal; last close ₹153.02, -6.4% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
