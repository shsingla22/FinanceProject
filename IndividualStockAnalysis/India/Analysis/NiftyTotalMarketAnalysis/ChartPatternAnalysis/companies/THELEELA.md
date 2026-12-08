# THELEELA — Leela Palaces Hotels & Resorts Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹706.70 on volume +91.4% vs normal; last close ₹703.85, -0.4% from the pivot.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/THELEELA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +68.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹703.85 | ₹744.20 | ₹384.50 | 5.4% | ₹654.95 | ₹551.15 | 715,519 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹706.70 | 2026-11-05 | ₹706.70 |
| low −8% | 2026-11-11 | ₹646.80 |
| Pivot | 2026-11-05 | ₹706.70 |
| Breakout | 2026-11-30 | ₹709.85 |
| Last close | 2026-12-07 | ₹703.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 83.8% from ₹384.50 (2025-12-09) to ₹706.70 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 11.6%, 7.0%, 5.9%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 47.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.5% from the base's high ₹706.70 to its low ₹646.80 (2026-11-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +59.6% from the double bottom pivot ₹442.75 (breakout 2026-06-15) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +91.4% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹709.85, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-07 | Breakout on 2026-11-02 over the pivot ₹650.40 on volume +243.8% vs normal; last close ₹703.85, +8.2% from the pivot | no | second length |
| Base on top of base | 2026-08-21 | Breakout on 2026-10-07 over the pivot ₹589.70 on volume -2.1% vs normal; last close ₹703.85, +19.4% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-19 over the pivot ₹527.00 on volume +149.3% vs normal; last close ₹703.85, +33.6% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market new lows |
| Base on top of base | 2026-01-02 | Breakout on 2026-06-19 over the pivot ₹472.75 on volume +815.4% vs normal; last close ₹703.85, +48.9% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, on top |
| Double bottom | 2026-01-16 | Breakout on 2026-06-15 over the pivot ₹442.75 on volume +496.7% vs normal; last close ₹703.85, +59.0% from the pivot | no | prior uptrend, handle length, upper half, above 10wk |
| Cup with handle | 2025-11-18 | Breakout on 2026-01-02 over the pivot ₹442.30 on volume +50.1% vs normal; last close ₹703.85, +59.1% from the pivot | no | prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
