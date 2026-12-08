# SHAKTIPUMP — Shakti Pumps (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹414.90 is 11.7% above the last close ₹371.60.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/SHAKTIPUMP.png)

**The market around it.** It ranks 781 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -43.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹371.60 | ₹796.20 | ₹336.85 | 53.3% | ₹377.58 | ₹471.70 | 1,842,980 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹414.90 | 2026-11-11 | ₹414.90 |
| low −19% | 2026-11-30 | ₹336.85 |
| Pivot | 2026-11-11 | ₹414.90 |
| Last close | 2026-12-07 | ₹371.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.0% under the year's high ₹813.00 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.3% from ₹345.00 (2026-11-02) to ₹414.90 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 16.6%, 7.5%, 5.8%, 17.4%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 12.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.8% from the base's high ₹414.90 to its low ₹336.85 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -30.1% from the double bottom pivot ₹593.60 (breakout 2026-05-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-12 | Breakout on 2026-05-07 over the pivot ₹593.60 on volume +130.1% vs normal; last close ₹371.60, -37.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, shakeout, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
