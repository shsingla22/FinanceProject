# STLNETWORK — STL NETWORKS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹47.09 is 2.8% above the last close ₹45.81.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/STLNETWORK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,068). It ranks 1,068 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +98.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹45.81 | ₹56.50 | ₹15.75 | 18.9% | ₹42.39 | ₹34.35 | 10,251,978 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹47.09 | 2026-11-13 | ₹47.09 |
| low −19% | 2026-11-25 | ₹38.02 |
| Pivot | 2026-11-13 | ₹47.09 |
| Last close | 2026-12-07 | ₹45.81 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.7% under the year's high ₹56.50 (2026-09-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 199.0% from ₹15.75 (2026-03-30) to ₹47.09 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.4%; the stock's usual weekly range 10.6%); ranges 12.6%, 14.7%, 12.4%, 12.9%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 83.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.3% from the base's high ₹47.09 to its low ₹38.02 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +49.5% from the double bottom pivot ₹31.50 (breakout 2026-09-08) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-21 | Breakout on 2026-09-08 over the pivot ₹31.50 on volume +585.6% vs normal; last close ₹45.81, +45.4% from the pivot | no | vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
