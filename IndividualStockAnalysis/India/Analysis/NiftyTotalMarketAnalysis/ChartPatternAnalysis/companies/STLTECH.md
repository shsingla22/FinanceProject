# STLTECH — Sterlite Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-27 over the pivot ₹683.50 on volume -7.0% vs normal; last close ₹605.30, -11.4% from the pivot.** Does not qualify — fails second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/STLTECH.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +474.9%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹605.30 | ₹1,051.10 | ₹84.60 | 42.4% | ₹743.13 | ₹684.53 | 2,540,382 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-04 | ₹604.45 |
| top +7% | 2026-08-05 | ₹634.65 |
| 2nd base low | 2026-08-21 | ₹601.00 |
| Pivot | 2026-08-13 | ₹683.50 |
| Breakout | 2026-08-27 | ₹695.85 |
| Last close | 2026-12-07 | ₹605.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-05): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-05): up 874.6% from ₹69.76 (2025-05-30) to ₹679.90 (2026-06-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 6.9%; the stock's usual weekly range 11.4%); ranges 12.7%, 10.9%, 11.0%, 14.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 66.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-04 over ₹592.35 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.1% over that pivot, to ₹634.65 on 2026-08-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹601.00 is 1.5% above the first base's pivot ₹592.35 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-27 the stock closed at a 52-week high; the Nifty 500 stood 2.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -7.0% against the 50-day average on 2026-08-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹695.85, +1.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-05 | Breakout on 2026-08-04 over the pivot ₹592.35 on volume +91.0% vs normal; last close ₹605.30, +2.2% from the pivot | no | vs market, base length, second bottom |
| High tight flag | 2026-03-12 | Breakout on 2026-04-09 over the pivot ₹205.73 on volume +38.4% vs normal; last close ₹605.30, +194.2% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Double bottom | 2026-03-12 | Breakout on 2026-04-08 over the pivot ₹197.80 on volume -39.6% vs normal; last close ₹605.30, +206.0% from the pivot | no | vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
