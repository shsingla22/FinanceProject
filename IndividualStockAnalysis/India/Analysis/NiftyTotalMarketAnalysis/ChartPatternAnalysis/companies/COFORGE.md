# COFORGE — Coforge Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹2,185.60 on volume +37.4% vs normal; last close ₹2,252.00, +3.0% from the pivot.** Does not qualify — fails clear uptrend, market new lows, breakout volume.

![weekly chart with the general market](../charts/COFORGE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +18.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,252.00 | ₹2,252.00 | ₹1,008.10 | 0.0% | ₹2,039.70 | ₹1,780.38 | 3,589,265 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-13 | ₹1,929.00 |
| top +12% | 2026-11-02 | ₹2,112.20 |
| 2nd base low | 2026-11-26 | ₹1,945.60 |
| Pivot | 2026-11-25 | ₹2,185.60 |
| Breakout | 2026-12-07 | ₹2,252.00 |
| Last close | 2026-12-07 | ₹2,252.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-31): the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-31): up 100.5% from ₹1,008.10 (2026-03-17) to ₹2,021.20 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.3%, 4.5%, 9.6%, 11.6%, 6.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 31.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20, 2026-12-04); 1 such down week(s) (2026-11-27) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-13 over ₹1,888.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.9% over that pivot, to ₹2,112.20 on 2026-11-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,945.60 is 3.1% above the first base's pivot ₹1,888.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +37.4% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,252.00, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-12-08 | Breakout on 2026-10-30 over the pivot ₹2,021.20 on volume +144.0% vs normal; last close ₹2,252.00, +11.4% from the pivot | no | saucer shallow, rounded, vs market, handle length, above 10wk, no wedge, handle drop |
| Flat base | 2026-08-31 | Breakout on 2026-10-30 over the pivot ₹2,021.20 on volume +144.0% vs normal; last close ₹2,252.00, +11.4% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-08-31 | Breakout on 2026-10-13 over the pivot ₹1,888.00 on volume +65.6% vs normal; last close ₹2,252.00, +19.3% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-08-05 | Breakout on 2026-08-20 over the pivot ₹1,836.40 on volume +24.5% vs normal; last close ₹2,252.00, +22.6% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-28 over the pivot ₹1,569.00 on volume +364.7% vs normal; last close ₹2,252.00, +43.5% from the pivot | no | clear uptrend, vs market, above 10wk |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-28 over the pivot ₹1,569.00 on volume +364.7% vs normal; last close ₹2,252.00, +43.5% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,523.60 on volume +20.3% vs normal; last close ₹2,252.00, +47.8% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2026-04-16 | Breakout on 2026-05-08 over the pivot ₹1,334.90 on volume +140.8% vs normal; last close ₹2,252.00, +68.7% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
