# ADANIENSOL — Adani Energy Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-04-08 over the pivot ₹1,051.80 on volume +128.6% vs normal; last close ₹1,335.00, +26.9% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/ADANIENSOL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +33.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,335.00 | ₹1,789.00 | ₹803.10 | 25.4% | ₹1,360.27 | ₹1,470.46 | 2,029,705 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,051.80 | 2026-02-25 | ₹1,051.80 |
| low −14% | 2026-04-02 | ₹903.15 |
| Pivot | 2026-02-25 | ₹1,051.80 |
| Breakout | 2026-04-08 | ₹1,073.30 |
| Last close | 2026-12-07 | ₹1,335.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.6% under the year's high ₹1,067.70 (2026-01-02); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.6% from ₹639.45 (2025-03-03) to ₹1,040.00 (2026-02-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.9%, 7.4%, 7.3%, 6.9%, 8.4%, 19.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 50.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-02-09 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 14.1% from the base's high ₹1,051.80 to its low ₹903.15 (2026-04-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +25.0% from the double bottom pivot ₹831.90 (breakout 2025-09-15) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +128.6% against the 50-day average on 2026-04-08 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,073.30, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-05 | Breakout on 2026-07-06 over the pivot ₹1,614.80 on volume +35.9% vs normal; last close ₹1,335.00, -17.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Flat base | 2026-04-28 | Breakout on 2026-05-27 over the pivot ₹1,489.00 on volume +109.8% vs normal; last close ₹1,335.00, -10.3% from the pivot | no | flat length, flat depth |
| Ascending base | 2026-03-18 | Breakout on 2026-05-25 over the pivot ₹1,383.40 on volume -12.9% vs normal; last close ₹1,335.00, -3.5% from the pivot | no | three pullbacks, higher lows, market pullbacks, breakout volume |
| Cup with handle | 2026-01-02 | Breakout on 2026-04-08 over the pivot ₹1,051.80 on volume +128.6% vs normal; last close ₹1,335.00, +26.9% from the pivot | no | vs market, rounded, upper half, above 10wk, handle drop |
| Double bottom | 2026-02-25 | Breakout on 2026-04-08 over the pivot ₹1,043.80 on volume +128.6% vs normal; last close ₹1,335.00, +27.9% from the pivot | no | base length, second bottom |
| Ascending base | 2025-08-19 | Breakout on 2026-01-02 over the pivot ₹1,050.00 on volume +7.4% vs normal; last close ₹1,335.00, +27.1% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
