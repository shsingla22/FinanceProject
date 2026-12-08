# RAMKY — RAMKY INFRA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹423.85 is 8.0% above the last close ₹392.45.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/RAMKY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,157). It ranks 1,157 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -32.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹392.45 | ₹601.60 | ₹244.00 | 34.8% | ₹340.48 | ₹369.11 | 361,698 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹423.85 | 2026-11-08 | ₹423.85 |
| low −14% | 2026-12-03 | ₹366.00 |
| Pivot | 2026-11-08 | ₹423.85 |
| Last close | 2026-12-07 | ₹392.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.1% under the year's high ₹653.00 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 73.7% from ₹244.00 (2026-10-23) to ₹423.85 (2026-11-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 30.9%, 8.0%, 7.9%, 5.1%, 4.6%, 6.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 9.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-08 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.6% from the base's high ₹423.85 to its low ₹366.00 (2026-12-03) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
