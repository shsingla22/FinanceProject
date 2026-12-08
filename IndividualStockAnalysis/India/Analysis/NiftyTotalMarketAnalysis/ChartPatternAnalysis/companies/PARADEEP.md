# PARADEEP — Paradeep Phosphates Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹149.30 is 6.7% above the last close ₹139.91.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/PARADEEP.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹139.91 | ₹170.50 | ₹99.70 | 17.9% | ₹140.01 | ₹142.62 | 2,441,262 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹149.30 | 2026-11-11 | ₹149.30 |
| low −9% | 2026-11-17 | ₹135.75 |
| Pivot | 2026-11-11 | ₹149.30 |
| Last close | 2026-12-07 | ₹139.91 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.4% under the year's high ₹180.80 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.7% from ₹99.70 (2026-03-09) to ₹149.30 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 7.9%, 5.0%, 4.7%, 4.9%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.1% from the base's high ₹149.30 to its low ₹135.75 (2026-11-17) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.1% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +1.2% from the double bottom pivot ₹147.60 (breakout 2026-07-29) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-12-30 | Breakout on 2026-08-25 over the pivot ₹159.50 on volume +546.6% vs normal; last close ₹139.91, -12.3% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, rounded, vs market, shakeout |
| Base on top of base | 2026-07-29 | Breakout on 2026-08-25 over the pivot ₹159.50 on volume +546.6% vs normal; last close ₹139.91, -12.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹147.60 on volume +4054.4% vs normal; last close ₹139.91, -5.2% from the pivot | no | clear uptrend, depth, vs market, base length |
| Base on top of base | 2026-07-03 | Breakout on 2026-07-29 over the pivot ₹149.20 on volume +4054.4% vs normal; last close ₹139.91, -6.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Flat base | 2026-04-24 | Breakout on 2026-06-22 over the pivot ₹138.90 on volume +17.0% vs normal; last close ₹139.91, +0.7% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
