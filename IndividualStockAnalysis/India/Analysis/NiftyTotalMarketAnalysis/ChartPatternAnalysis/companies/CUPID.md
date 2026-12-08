# CUPID — Cupid Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹393.00 on volume +69.6% vs normal; last close ₹453.75, +15.5% from the pivot.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/CUPID.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +550.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹453.75 | ₹454.00 | ₹64.80 | 0.1% | ₹372.01 | ₹274.32 | 19,711,661 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹354.00 |
| top +10% | 2026-11-12 | ₹389.00 |
| 2nd base low | 2026-11-17 | ₹351.85 |
| Pivot | 2026-11-13 | ₹393.00 |
| Breakout | 2026-11-30 | ₹419.95 |
| Last close | 2026-12-07 | ₹453.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-12): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-12): up 782.3% from ₹41.82 (2025-10-08) to ₹368.95 (2026-10-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.8%; the stock's usual weekly range 11.4%); ranges 15.2%, 8.1%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 68.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-11 over ₹352.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.2% over that pivot, to ₹389.00 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹351.85 is 0.3% under the first base's pivot ₹352.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +69.6% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹419.95, +6.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-12 | Breakout on 2026-11-12 over the pivot ₹368.95 on volume +176.1% vs normal; last close ₹453.75, +23.0% from the pivot | no | flat length, flat depth |
| Cup with handle | 2026-10-12 | Breakout on 2026-11-11 over the pivot ₹352.85 on volume -52.0% vs normal; last close ₹453.75, +28.6% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| High tight flag | 2026-08-14 | Breakout on 2026-09-30 over the pivot ₹299.00 on volume +154.2% vs normal; last close ₹453.75, +51.8% from the pivot | no | pole weeks |
| High tight flag | 2026-07-08 | Breakout on 2026-07-28 over the pivot ₹226.00 on volume +39.0% vs normal; last close ₹453.75, +100.8% from the pivot | no | flag volume, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹135.00 on volume -3.9% vs normal; last close ₹453.75, +236.1% from the pivot | no | flat length, flat depth, breakout volume |
| Cup with handle | 2026-01-02 | Breakout on 2026-04-17 over the pivot ₹96.60 on volume +68.8% vs normal; last close ₹453.75, +369.7% from the pivot | no | vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
