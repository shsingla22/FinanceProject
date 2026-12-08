# NIBE — NIBE LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹1,280.00 is 11.0% above the last close ₹1,153.60.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/NIBE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,200). It ranks 1,200 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +8.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,153.60 | ₹1,848.00 | ₹809.60 | 37.6% | ₹1,177.99 | ₹1,372.28 | 118,263 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,280.00 | 2026-11-12 | ₹1,280.00 |
| low −19% | 2026-11-25 | ₹1,040.00 |
| Pivot | 2026-11-12 | ₹1,280.00 |
| Last close | 2026-12-07 | ₹1,153.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.7% under the year's high ₹1,848.00 (2026-06-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.1% from ₹809.60 (2026-03-30) to ₹1,280.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.3%; the stock's usual weekly range 10.5%); ranges 9.2%, 9.6%, 8.5%, 13.4%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 45.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.8% from the base's high ₹1,280.00 to its low ₹1,040.00 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.2% from the saucer with handle pivot ₹1,584.80 (breakout 2026-06-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-07-28 | Breakout on 2026-06-05 over the pivot ₹1,584.80 on volume +129.6% vs normal; last close ₹1,153.60, -27.2% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, shakeout, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
