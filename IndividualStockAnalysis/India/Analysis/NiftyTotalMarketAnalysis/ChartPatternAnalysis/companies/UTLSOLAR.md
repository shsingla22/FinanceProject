# UTLSOLAR — Fujiyama Power Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-17 over the pivot ₹432.05 on volume +200.9% vs normal; last close ₹315.20, -27.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails short advance, market new lows.

![weekly chart with the general market](../charts/UTLSOLAR.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +53.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹315.20 | ₹494.25 | ₹172.00 | 36.2% | ₹346.01 | ₹367.50 | 397,729 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-01 | ₹339.25 |
| top +22% | 2026-07-13 | ₹401.80 |
| 2nd base low | 2026-07-17 | ₹353.50 |
| Pivot | 2026-08-14 | ₹432.05 |
| Breakout | 2026-08-17 | ₹464.40 |
| Last close | 2026-12-07 | ₹315.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-05): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-05): up 112.2% from ₹172.00 (2026-03-05) to ₹365.00 (2026-06-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 13.4%, 7.2%, 7.6%, 7.7%, 11.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 48.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-17) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-01 over ₹330.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +21.8% over that pivot, to ₹401.80 on 2026-07-13 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹353.50 is 7.1% above the first base's pivot ₹330.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 25 sessions (5.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-17 the stock closed at a 52-week high; the Nifty 500 stood 2.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +200.9% against the 50-day average on 2026-08-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹464.40, +7.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-04 | Breakout on 2026-07-10 over the pivot ₹365.00 on volume +209.9% vs normal; last close ₹315.20, -13.6% from the pivot | no | short advance, market new lows |
| Cup with handle | 2026-06-05 | Breakout on 2026-07-01 over the pivot ₹330.00 on volume -53.7% vs normal; last close ₹315.20, -4.5% from the pivot | no | vs market, rounded, base length, shakeout, upper half, breakout volume |
| Flat base | 2026-04-29 | Breakout on 2026-05-29 over the pivot ₹313.00 on volume +77.8% vs normal; last close ₹315.20, +0.7% from the pivot | no | flat length, flat depth |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-26 over the pivot ₹286.75 on volume -17.8% vs normal; last close ₹315.20, +9.9% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume |
| Cup with handle | 2026-02-18 | Breakout on 2026-04-06 over the pivot ₹205.80 on volume +293.7% vs normal; last close ₹315.20, +53.2% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
