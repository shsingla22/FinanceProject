# ADANIPOWER — Adani Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 69 sessions; pivot ₹217.40 is 9.9% above the last close ₹197.76.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/ADANIPOWER.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +34.2%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹197.76 | ₹254.20 | ₹128.10 | 22.2% | ₹197.79 | ₹209.74 | 20,574,263 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹217.40 | 2026-08-27 | ₹217.40 |
| low −19% | 2026-10-23 | ₹175.31 |
| Pivot | 2026-08-27 | ₹217.40 |
| Last close | 2026-12-07 | ₹197.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.5% under the year's high ₹254.20 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.3% from ₹116.70 (2025-08-29) to ₹217.40 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 8.4%, 3.4%, 4.7%, 5.6%, 7.1%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 96.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 69 sessions (13.8 weeks) from 2026-08-27 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.4% from the base's high ₹217.40 to its low ₹175.31 (2026-10-23) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +48.5% from the double bottom pivot ₹146.43 (breakout 2026-03-12) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 11 sessions; pivot ₹216.16 is 9.3% above the last close ₹197.76 | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-08-27 | Breakout on 2026-11-19 over the pivot ₹209.49 on volume -1.6% vs normal; last close ₹197.76, -5.6% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, upper half, breakout volume |
| Flat base | 2026-05-05 | Breakout on 2026-05-26 over the pivot ₹234.60 on volume +83.6% vs normal; last close ₹197.76, -15.7% from the pivot — since fallen below the base's last low | no | flat length |
| Double bottom | 2025-09-23 | Breakout on 2026-04-10 over the pivot ₹174.39 on volume +74.9% vs normal; last close ₹197.76, +13.4% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-02-04 | Breakout on 2026-04-02 over the pivot ₹158.20 on volume +133.0% vs normal; last close ₹197.76, +25.0% from the pivot (the same base also meets the base on top of base and flat base rules) | no | on top |
| Double bottom | 2026-02-05 | Breakout on 2026-03-12 over the pivot ₹146.43 on volume +346.0% vs normal; last close ₹197.76, +35.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2025-10-21 | Breakout on 2026-02-04 over the pivot ₹153.16 on volume +454.3% vs normal; last close ₹197.76, +29.1% from the pivot | no | vs market, second bottom |
| Flat base | 2026-01-01 | Breakout on 2026-02-04 over the pivot ₹153.16 on volume +454.3% vs normal; last close ₹197.76, +29.1% from the pivot | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
