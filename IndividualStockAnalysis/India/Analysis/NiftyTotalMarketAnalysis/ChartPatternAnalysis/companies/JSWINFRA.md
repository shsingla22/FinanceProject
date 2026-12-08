# JSWINFRA — JSW Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-22 over the pivot ₹356.95 on volume +378.5% vs normal; last close ₹345.05, -3.3% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/JSWINFRA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +27.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹345.05 | ₹375.50 | ₹233.42 | 8.1% | ₹338.61 | ₹329.13 | 2,625,441 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-13 | ₹351.20 |
| top +4% | 2026-07-13 | ₹355.80 |
| 2nd base low | 2026-07-30 | ₹310.10 |
| Pivot | 2026-09-18 | ₹356.95 |
| Breakout | 2026-09-22 | ₹367.60 |
| Last close | 2026-12-07 | ₹345.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-09-24): the left peak is 1.7% under the year's high ₹355.00 (2024-09-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-09-24): up 59.9% from ₹218.20 (2025-02-18) to ₹349.00 (2025-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 3.8%, 4.0%, 4.9%, 4.7%, 11.2%, 8.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 82.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-07-13 over ₹343.45 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹355.80 on 2026-07-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹310.10 is 9.7% under the first base's pivot ₹343.45 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 50 sessions (10.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-22 the stock closed at a 52-week high; the Nifty 500 stood 5.4% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +378.5% against the 50-day average on 2026-09-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹367.60, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-22 | Second base forming for 52 sessions; pivot ₹375.50 is 8.8% above the last close ₹345.05 (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-09-22 | Breakout on 2026-11-23 over the pivot ₹352.15 on volume +41.2% vs normal; last close ₹345.05, -2.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-07-13 | Breakout on 2026-09-22 over the pivot ₹355.00 on volume +378.5% vs normal; last close ₹345.05, -2.8% from the pivot | no | vs market, base length, second bottom |
| Ascending base | 2026-05-11 | Breakout on 2026-09-22 over the pivot ₹355.80 on volume +378.5% vs normal; last close ₹345.05, -3.0% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Double bottom | 2026-08-12 | Breakout on 2026-09-21 over the pivot ₹349.20 on volume +19.9% vs normal; last close ₹345.05, -1.2% from the pivot | no | depth, base length, breakout volume |
| Saucer with handle | 2025-09-24 | Breakout on 2026-07-13 over the pivot ₹343.45 on volume +292.8% vs normal; last close ₹345.05, +0.5% from the pivot | no | saucer shallow |
| Base on top of base | 2026-06-24 | Breakout on 2026-07-13 over the pivot ₹343.45 on volume +292.8% vs normal; last close ₹345.05, +0.5% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-04-27 | Breakout on 2026-06-18 over the pivot ₹301.30 on volume +199.9% vs normal; last close ₹345.05, +14.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-12-24 | Breakout on 2026-04-27 over the pivot ₹279.75 on volume -2.7% vs normal; last close ₹345.05, +23.3% from the pivot | no | clear uptrend, breakout volume |
| Double bottom | 2026-03-06 | Breakout on 2026-04-10 over the pivot ₹261.85 on volume +21.4% vs normal; last close ₹345.05, +31.8% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
