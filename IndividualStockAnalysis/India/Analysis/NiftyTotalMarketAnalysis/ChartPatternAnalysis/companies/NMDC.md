# NMDC — NMDC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2025-12-23 over the pivot ₹79.24 on volume +373.0% vs normal; last close ₹67.80, -14.4% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/NMDC.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹67.80 | ₹97.49 | ₹65.15 | 30.4% | ₹68.98 | ₹79.55 | 17,173,212 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹79.24 | 2025-10-09 | ₹79.24 |
| low −9% | 2025-11-25 | ₹72.24 |
| Pivot | 2025-10-09 | ₹79.24 |
| Breakout | 2025-12-23 | ₹81.53 |
| Last close | 2026-12-07 | ₹67.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.3% under the year's high ₹82.83 (2024-12-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.1% from ₹59.53 (2025-04-09) to ₹79.24 (2025-10-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.6%, 3.9%, 4.3%, 6.2%, 4.2%, 8.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-10-24) traded 58.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-26); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 51 sessions (10.2 weeks) from 2025-10-09 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 8.8% from the base's high ₹79.24 to its low ₹72.24 (2025-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.8% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +14.7% from the cup with handle pivot ₹69.10 (breakout 2025-05-14) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +373.0% against the 50-day average on 2025-12-23 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹81.53, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹73.07 is 7.8% above the last close ₹67.80 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-04-27 | Breakout on 2026-05-14 over the pivot ₹92.77 on volume +56.2% vs normal; last close ₹67.80, -26.9% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Double bottom | 2026-01-08 | Breakout on 2026-04-15 over the pivot ₹86.39 on volume -21.0% vs normal; last close ₹67.80, -21.5% from the pivot | no | vs market, second bottom, breakout volume |
| Base on top of base | 2026-01-07 | Breakout on 2026-04-15 over the pivot ₹86.72 on volume -21.0% vs normal; last close ₹67.80, -21.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | breakout volume |
| Base on top of base | 2026-02-04 | Breakout on 2026-04-15 over the pivot ₹86.40 on volume -21.0% vs normal; last close ₹67.80, -21.5% from the pivot — since fallen below the base's last low | no | on top, breakout volume |
| Double bottom | 2026-02-04 | Breakout on 2026-04-09 over the pivot ₹83.56 on volume -7.5% vs normal; last close ₹67.80, -18.9% from the pivot | no | base length, breakout volume |
| Cup with handle | 2026-01-08 | Breakout on 2026-02-04 over the pivot ₹85.05 on volume +194.3% vs normal; last close ₹67.80, -20.3% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
