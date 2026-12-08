# CESC — CESC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹139.49 is 10.8% above the last close ₹125.95.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/CESC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -26.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹125.95 | ₹204.50 | ₹122.05 | 38.4% | ₹128.36 | ₹149.80 | 2,410,759 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹139.49 | 2026-10-14 | ₹139.49 |
| low −13% | 2026-12-04 | ₹122.05 |
| Pivot | 2026-10-14 | ₹139.49 |
| Last close | 2026-12-07 | ₹125.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.8% under the year's high ₹204.50 (2026-05-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.7% from ₹128.31 (2026-10-08) to ₹139.49 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 8.1%, 4.7%, 5.0%, 4.6%, 5.1%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.5% from the base's high ₹139.49 to its low ₹122.05 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -15.8% from the cup with handle pivot ₹165.60 (breakout 2026-04-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-12-03 | Breakout on 2026-04-16 over the pivot ₹165.60 on volume +174.2% vs normal; last close ₹125.95, -23.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, upper half, above 10wk, no wedge |
| Flat base | 2026-03-13 | Breakout on 2026-04-16 over the pivot ₹165.60 on volume +174.2% vs normal; last close ₹125.95, -23.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
