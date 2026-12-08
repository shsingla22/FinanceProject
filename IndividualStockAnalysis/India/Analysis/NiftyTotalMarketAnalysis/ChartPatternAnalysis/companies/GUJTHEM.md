# GUJTHEM — GUJARAT THEMIS BIOSYN LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹397.00 is 13.4% above the last close ₹350.15.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/GUJTHEM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 879). It ranks 879 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -14.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹350.15 | ₹470.05 | ₹225.05 | 25.5% | ₹358.26 | ₹378.11 | 204,244 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹397.00 | 2026-11-04 | ₹397.00 |
| low −17% | 2026-11-30 | ₹331.30 |
| Pivot | 2026-11-04 | ₹397.00 |
| Last close | 2026-12-07 | ₹350.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹471.80 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 76.4% from ₹225.05 (2026-03-30) to ₹397.00 (2026-11-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.3%; the stock's usual weekly range 10.4%); ranges 9.0%, 5.0%, 9.8%, 4.8%, 5.5%, 6.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 39.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹397.00 to its low ₹331.30 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -16.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -3.7% from the cup with handle pivot ₹412.45 (breakout 2026-05-27) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-27 | Breakout on 2026-09-08 over the pivot ₹431.00 on volume +596.3% vs normal; last close ₹350.15, -18.8% from the pivot | no | clear uptrend, vs market, second bottom |
| Cup with handle | 2025-12-26 | Breakout on 2026-05-27 over the pivot ₹412.45 on volume +737.3% vs normal; last close ₹350.15, -15.1% from the pivot | no | depth, vs market, rounded, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
