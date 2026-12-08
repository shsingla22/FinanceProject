# AUROPHARMA — Aurobindo Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-03 over the pivot ₹1,859.90 on volume +73.0% vs normal; last close ₹1,915.00, +3.0% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/AUROPHARMA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +57.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,915.00 | ₹1,915.00 | ₹1,106.00 | 0.0% | ₹1,764.76 | ₹1,645.29 | 1,219,059 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹1,785.00 |
| top +7% | 2026-11-09 | ₹1,856.10 |
| 2nd base low | 2026-11-19 | ₹1,778.00 |
| Pivot | 2026-11-11 | ₹1,859.90 |
| Breakout | 2026-12-03 | ₹1,878.40 |
| Last close | 2026-12-07 | ₹1,915.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-24): up 63.1% from ₹1,066.80 (2025-10-08) to ₹1,740.00 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 4.1%, 4.0%, 3.9%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 73.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-05 over ₹1,740.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.7% over that pivot, to ₹1,856.10 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,778.00 is 2.2% above the first base's pivot ₹1,740.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-03 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +73.0% against the 50-day average on 2026-12-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,878.40, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2024-10-09 | Breakout on 2026-11-05 over the pivot ₹1,740.00 on volume +333.2% vs normal; last close ₹1,915.00, +10.1% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market pullbacks |
| Base on top of base | 2026-08-07 | Breakout on 2026-08-31 over the pivot ₹1,682.40 on volume +110.6% vs normal; last close ₹1,915.00, +13.8% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-07-03 | Breakout on 2026-08-07 over the pivot ₹1,636.80 on volume +62.9% vs normal; last close ₹1,915.00, +17.0% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Flat base | 2026-05-21 | Breakout on 2026-06-25 over the pivot ₹1,550.90 on volume +48.7% vs normal; last close ₹1,915.00, +23.5% from the pivot | no | flat length |
| Double bottom | 2026-05-21 | Breakout on 2026-06-19 over the pivot ₹1,496.50 on volume +85.2% vs normal; last close ₹1,915.00, +28.0% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-01 over the pivot ₹1,330.00 on volume +38.8% vs normal; last close ₹1,915.00, +44.0% from the pivot | no | prior uptrend, second length, breakout volume |
| Base on top of base | 2025-11-17 | Breakout on 2026-03-10 over the pivot ₹1,270.80 on volume +38.1% vs normal; last close ₹1,915.00, +50.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-01-07 | Breakout on 2026-02-26 over the pivot ₹1,218.70 on volume +66.9% vs normal; last close ₹1,915.00, +57.1% from the pivot | no | prior uptrend, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
