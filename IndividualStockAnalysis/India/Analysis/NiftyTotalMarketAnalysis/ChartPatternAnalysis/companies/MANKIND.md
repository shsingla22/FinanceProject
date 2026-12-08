# MANKIND — Mankind Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹2,714.00 on volume +120.9% vs normal; last close ₹2,750.00, +1.3% from the pivot.** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/MANKIND.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +23.3%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,750.00 | ₹2,776.70 | ₹1,909.70 | 1.0% | ₹2,542.67 | ₹2,465.22 | 668,375 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-08 | ₹2,582.90 |
| top +6% | 2026-11-09 | ₹2,705.00 |
| 2nd base low | 2026-11-19 | ₹2,584.00 |
| Pivot | 2026-11-27 | ₹2,714.00 |
| Breakout | 2026-11-30 | ₹2,730.00 |
| Last close | 2026-12-07 | ₹2,750.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-29): the left peak is 2.0% under the year's high ₹2,694.90 (2025-07-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-29): up 38.3% from ₹1,909.70 (2026-03-23) to ₹2,642.00 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.0%; the stock's usual weekly range 4.9%); ranges 4.5%, 4.1%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-08 over ₹2,559.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.7% over that pivot, to ₹2,705.00 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,584.00 is 1.0% above the first base's pivot ₹2,559.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +120.9% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,730.00, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-20 | Breakout on 2026-11-09 over the pivot ₹2,642.00 on volume +152.8% vs normal; last close ₹2,750.00, +4.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-07-29 | Breakout on 2026-11-08 over the pivot ₹2,559.00 on volume -77.7% vs normal; last close ₹2,750.00, +7.5% from the pivot | no | breakout volume |
| Flat base | 2026-01-07 | Breakout on 2026-05-06 over the pivot ₹2,329.90 on volume +56.2% vs normal; last close ₹2,750.00, +18.0% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Base on top of base | 2026-02-26 | Breakout on 2026-04-23 over the pivot ₹2,284.90 on volume +95.1% vs normal; last close ₹2,750.00, +20.4% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-01-07 | Breakout on 2026-02-25 over the pivot ₹2,089.90 on volume +112.3% vs normal; last close ₹2,750.00, +31.6% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
