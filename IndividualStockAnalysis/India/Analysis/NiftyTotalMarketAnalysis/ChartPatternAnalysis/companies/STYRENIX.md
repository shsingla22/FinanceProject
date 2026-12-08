# STYRENIX — Styrenix Performance Materials Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹1,925.40 is 7.3% above the last close ₹1,794.60.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/STYRENIX.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -12.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,794.60 | ₹2,653.00 | ₹1,695.00 | 32.4% | ₹1,860.99 | ₹2,090.82 | 35,153 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,925.40 | 2026-11-13 | ₹1,925.40 |
| low −12% | 2026-12-04 | ₹1,695.00 |
| Pivot | 2026-11-13 | ₹1,925.40 |
| Last close | 2026-12-07 | ₹1,794.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.4% under the year's high ₹2,653.00 (2026-08-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.9% from ₹1,720.00 (2026-10-28) to ₹1,925.40 (2026-11-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 4.9%, 4.1%, 6.1%, 4.1%, 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 41.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.0% from the base's high ₹1,925.40 to its low ₹1,695.00 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.1% from the double bottom pivot ₹2,379.70 (breakout 2026-06-22) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-21 | Breakout on 2026-07-21 over the pivot ₹2,440.20 on volume +1342.2% vs normal; last close ₹1,794.60, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, handle length, upper half, above 10wk |
| Base on top of base | 2026-04-24 | Breakout on 2026-07-21 over the pivot ₹2,440.20 on volume +1342.2% vs normal; last close ₹1,794.60, -26.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-21 over the pivot ₹2,424.00 on volume +1342.2% vs normal; last close ₹1,794.60, -26.0% from the pivot — since fallen below the base's last low | no | clear uptrend, market new lows |
| Double bottom | 2026-04-27 | Breakout on 2026-06-22 over the pivot ₹2,379.70 on volume +89.4% vs normal; last close ₹1,794.60, -24.6% from the pivot | no | clear uptrend, depth, vs market, base length |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-13 over the pivot ₹2,105.00 on volume +112.9% vs normal; last close ₹1,794.60, -14.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Flat base | 2026-02-10 | Breakout on 2026-03-11 over the pivot ₹2,025.00 on volume +204.7% vs normal; last close ₹1,794.60, -11.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
