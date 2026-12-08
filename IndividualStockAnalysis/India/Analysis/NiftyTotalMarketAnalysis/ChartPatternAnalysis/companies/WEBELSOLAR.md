# WEBELSOLAR — Websol Energy System Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 21 sessions; pivot ₹76.57 is 5.4% above the last close ₹72.68.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/WEBELSOLAR.png)

**The market around it.** It ranks 996 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.68 | ₹128.31 | ₹50.40 | 43.4% | ₹67.10 | ₹84.12 | 1,927,247 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −19% | 2026-11-25 | ₹61.82 |
| base high ₹76.57 | 2026-12-07 | ₹76.57 |
| Pivot | 2026-12-07 | ₹76.57 |
| Last close | 2026-12-07 | ₹72.68 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 45.2% under the year's high ₹137.90 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.0% from ₹50.40 (2026-03-09) to ₹75.60 (2026-11-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.7%; the stock's usual weekly range 11.2%); ranges 15.8%, 6.2%, 13.9%, 6.3%, 9.6%, 13.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 71.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-06 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.3% from the base's high ₹76.57 to its low ₹61.82 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
