# KRSNAA — KRSNAA DIAGNOSTICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹540.50 is 1.7% above the last close ₹531.40.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/KRSNAA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,226). It ranks 1,226 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -34.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹531.40 | ₹817.40 | ₹463.10 | 35.0% | ₹515.89 | ₹539.16 | 75,457 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹540.50 | 2026-11-13 | ₹540.50 |
| low −9% | 2026-11-27 | ₹490.05 |
| Pivot | 2026-11-13 | ₹540.50 |
| Last close | 2026-12-07 | ₹531.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.5% under the year's high ₹838.00 (2025-11-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.7% from ₹463.10 (2026-11-03) to ₹540.50 (2026-11-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 10.9%, 6.6%, 8.1%, 5.8%, 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 79.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.3% from the base's high ₹540.50 to its low ₹490.05 (2026-11-27) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
