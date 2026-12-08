# NRBBEARING — NRB BEARING LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹494.00 is 0.7% above the last close ₹490.65.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/NRBBEARING.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 819). It ranks 819 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +60.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹490.65 | ₹559.90 | ₹212.55 | 12.4% | ₹460.68 | ₹450.92 | 442,157 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-11-25 | ₹414.40 |
| base high ₹494.00 | 2026-12-01 | ₹494.00 |
| Pivot | 2026-12-01 | ₹494.00 |
| Last close | 2026-12-07 | ₹490.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.8% under the year's high ₹559.90 (2026-09-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 129.8% from ₹212.55 (2026-03-30) to ₹488.40 (2026-11-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 14.8%, 5.7%, 5.1%, 6.5%, 9.4%, 5.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 43.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-04 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.1% from the base's high ₹494.00 to its low ₹414.40 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +8.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-09-10 over the pivot ₹503.90 on volume +222.6% vs normal; last close ₹490.65, -2.6% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| High tight flag | 2026-06-10 | Breakout on 2026-08-10 over the pivot ₹468.00 on volume +106.7% vs normal; last close ₹490.65, +4.8% from the pivot (the same base also meets the flat base rules) | no | pole weeks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
