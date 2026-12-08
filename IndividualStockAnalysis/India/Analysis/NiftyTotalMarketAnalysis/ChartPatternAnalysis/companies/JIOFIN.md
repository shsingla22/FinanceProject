# JIOFIN — Jio Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹233.87 is 7.6% above the last close ₹217.40.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/JIOFIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -28.7%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹217.40 | ₹308.15 | ₹202.51 | 29.4% | ₹217.94 | ₹231.86 | 14,231,514 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹233.87 | 2026-11-11 | ₹233.87 |
| low −8% | 2026-12-04 | ₹214.75 |
| Pivot | 2026-11-11 | ₹233.87 |
| Last close | 2026-12-07 | ₹217.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.2% under the year's high ₹316.85 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.5% from ₹202.51 (2026-10-23) to ₹233.87 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 3.1%, 3.6%, 4.8%, 5.6%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 21.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.2% from the base's high ₹233.87 to its low ₹214.75 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.2% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -4.6% from the double bottom pivot ₹245.15 (breakout 2026-07-30) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-29 | Breakout on 2026-07-30 over the pivot ₹245.15 on volume +6.8% vs normal; last close ₹217.40, -11.3% from the pivot | no | clear uptrend, prior uptrend, depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
