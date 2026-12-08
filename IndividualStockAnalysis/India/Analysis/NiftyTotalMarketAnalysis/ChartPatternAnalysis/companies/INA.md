# INA — INSOLATION ENERGY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹77.45 is 7.4% above the last close ₹72.11.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/INA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,180). It ranks 1,180 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -25.5%, Nifty 500 +9.9%, Nifty Microcap 250 +26.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.11 | ₹161.81 | ₹62.03 | 55.4% | ₹70.84 | ₹95.57 | 630,840 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹77.45 | 2026-11-05 | ₹77.45 |
| low −15% | 2026-11-25 | ₹66.00 |
| Pivot | 2026-11-05 | ₹77.45 |
| Last close | 2026-12-07 | ₹72.11 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 52.1% under the year's high ₹161.81 (2026-04-28) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.9% from ₹62.03 (2026-10-26) to ₹77.45 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 7.2%; the stock's usual weekly range 12.0%); ranges 13.2%, 8.8%, 6.7%, 7.3%, 7.3%, 4.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 95.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹77.45 to its low ₹66.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
