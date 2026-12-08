# RTNPOWER — RattanIndia Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹7.39 is 15.6% above the last close ₹6.39.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/RTNPOWER.png)

**The market around it.** It ranks 938 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -36.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹6.39 | ₹10.59 | ₹5.88 | 39.7% | ₹6.52 | ₹7.81 | 12,896,228 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹7.39 | 2026-11-11 | ₹7.39 |
| low −16% | 2026-11-25 | ₹6.20 |
| Pivot | 2026-11-11 | ₹7.39 |
| Last close | 2026-12-07 | ₹6.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.4% under the year's high ₹10.94 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 25.7% from ₹5.88 (2026-10-22) to ₹7.39 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 10.3%, 10.0%, 5.9%, 3.9%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹7.39 to its low ₹6.20 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-05 | Breakout on 2026-04-15 over the pivot ₹9.28 on volume +110.8% vs normal; last close ₹6.39, -31.1% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Flat base | 2026-03-13 | Breakout on 2026-04-08 over the pivot ₹8.69 on volume +96.0% vs normal; last close ₹6.39, -26.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
