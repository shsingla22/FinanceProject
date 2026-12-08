# CAMPUS — Campus Activewear Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹215.50 is 5.1% above the last close ₹205.03.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/CAMPUS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -25.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹205.03 | ₹284.75 | ₹182.15 | 28.0% | ₹196.79 | ₹217.27 | 539,317 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −15% | 2026-11-30 | ₹183.71 |
| base high ₹215.50 | 2026-12-02 | ₹215.50 |
| Pivot | 2026-12-02 | ₹215.50 |
| Last close | 2026-12-07 | ₹205.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.9% under the year's high ₹286.55 (2025-11-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.0% from ₹182.15 (2026-10-28) to ₹209.50 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 9.7%, 3.8%, 4.2%, 4.5%, 15.6%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 55.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.8% from the base's high ₹215.50 to its low ₹183.71 (2026-11-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Breakout on 2026-12-03 over the pivot ₹204.47 on volume -33.2% vs normal; last close ₹205.03, +0.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Double bottom | 2025-10-16 | Breakout on 2026-02-10 over the pivot ₹281.75 on volume +374.5% vs normal; last close ₹205.03, -27.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, second bottom, shakeout, upper half, no wedge |
| Double bottom | 2025-11-12 | Breakout on 2026-02-02 over the pivot ₹266.85 on volume +1468.2% vs normal; last close ₹205.03, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| Flat base | 2026-01-09 | Breakout on 2026-02-02 over the pivot ₹265.15 on volume +1468.2% vs normal; last close ₹205.03, -22.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
