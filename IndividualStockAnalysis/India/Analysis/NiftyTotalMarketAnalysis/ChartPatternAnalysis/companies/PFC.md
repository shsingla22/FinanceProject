# PFC — Power Finance Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 37 sessions; pivot ₹349.50 is 7.6% above the last close ₹324.90.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/PFC.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -10.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹324.90 | ₹486.50 | ₹310.30 | 33.2% | ₹326.31 | ₹371.02 | 8,761,970 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹349.50 | 2026-10-14 | ₹349.50 |
| low −11% | 2026-10-26 | ₹310.30 |
| Pivot | 2026-10-14 | ₹349.50 |
| Last close | 2026-12-07 | ₹324.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.2% under the year's high ₹486.50 (2026-04-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.5% from ₹313.35 (2026-10-01) to ₹349.50 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 5.2%, 5.8%, 5.3%, 3.9%, 6.5%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 87.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.2% from the base's high ₹349.50 to its low ₹310.30 (2026-10-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-03-18 | Breakout on 2026-04-15 over the pivot ₹438.80 on volume +38.1% vs normal; last close ₹324.90, -26.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, second length, breakout volume |
| Double bottom | 2026-02-09 | Breakout on 2026-03-18 over the pivot ₹426.90 on volume +69.9% vs normal; last close ₹324.90, -23.9% from the pivot | no | clear uptrend, depth, base length |
| Base on top of base | 2026-02-04 | Breakout on 2026-03-18 over the pivot ₹430.40 on volume +69.9% vs normal; last close ₹324.90, -24.5% from the pivot — since fallen below the base's last low (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend |
| Flat base | 2025-10-30 | Breakout on 2026-02-04 over the pivot ₹411.10 on volume +210.9% vs normal; last close ₹324.90, -21.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth |
| Cup with handle | 2025-10-01 | Breakout on 2026-01-28 over the pivot ₹381.50 on volume +117.5% vs normal; last close ₹324.90, -14.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
