# TRITURBINE — Triveni Turbine Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹519.70 is 13.1% above the last close ₹459.60.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/TRITURBINE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹459.60 | ₹787.60 | ₹428.35 | 41.6% | ₹479.17 | ₹573.85 | 850,685 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹519.70 | 2026-11-12 | ₹519.70 |
| low −14% | 2026-11-25 | ₹445.50 |
| Pivot | 2026-11-12 | ₹519.70 |
| Last close | 2026-12-07 | ₹459.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹787.60 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.3% from ₹428.35 (2026-03-23) to ₹519.70 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 7.3%, 10.5%, 6.6%, 10.4%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.3% from the base's high ₹519.70 to its low ₹445.50 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -14.0% from the cup with handle pivot ₹604.65 (breakout 2026-05-15) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-27 | Ascending base forming for 172 sessions; pivot ₹532.70 is 15.9% above the last close ₹459.60 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Cup with handle | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹604.65 on volume +30.1% vs normal; last close ₹459.60, -24.0% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, breakout volume |
| Saucer with handle | 2025-07-18 | Breakout on 2026-05-15 over the pivot ₹605.95 on volume +30.1% vs normal; last close ₹459.60, -24.2% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, rounded, vs market, shakeout, upper half, breakout volume |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-15 over the pivot ₹605.95 on volume +30.1% vs normal; last close ₹459.60, -24.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, breakout volume |
| Double bottom | 2025-07-18 | Breakout on 2026-04-20 over the pivot ₹554.95 on volume +7698.2% vs normal; last close ₹459.60, -17.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, middle |
| Double bottom | 2025-11-11 | Breakout on 2026-04-20 over the pivot ₹554.95 on volume +7698.2% vs normal; last close ₹459.60, -17.2% from the pivot | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
