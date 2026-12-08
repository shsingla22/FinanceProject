# ICRA — ICRA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹4,842.90 is 4.9% above the last close ₹4,618.50.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/ICRA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 900). It ranks 900 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,618.50 | ₹6,500.00 | ₹4,198.20 | 28.9% | ₹4,459.09 | ₹4,827.01 | 18,846 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-11-02 | ₹4,275.10 |
| base high ₹4,842.90 | 2026-12-07 | ₹4,842.90 |
| Pivot | 2026-12-07 | ₹4,842.90 |
| Last close | 2026-12-07 | ₹4,618.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.1% under the year's high ₹6,620.00 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.2% from ₹4,198.20 (2026-09-30) to ₹4,625.00 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.6%, 2.3%, 4.1%, 2.2%, 4.5%, 5.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 62.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.7% from the base's high ₹4,842.90 to its low ₹4,275.10 (2026-11-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-07 | Breakout on 2026-01-30 over the pivot ₹6,267.00 on volume +34.1% vs normal; last close ₹4,618.50, -26.3% from the pivot | no | prior uptrend, depth, base length, breakout volume |
| Double bottom | 2025-10-29 | Breakout on 2026-01-07 over the pivot ₹6,319.00 on volume +102.8% vs normal; last close ₹4,618.50, -26.9% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
