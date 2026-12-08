# ANTHEM — Anthem Biosciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹993.95 on volume +100.7% vs normal; last close ₹1,101.60, +10.8% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/ANTHEM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +67.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,101.60 | ₹1,109.00 | ₹579.15 | 0.7% | ₹928.45 | ₹861.39 | 611,862 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹913.55 |
| top +10% | 2026-11-09 | ₹989.10 |
| 2nd base low | 2026-11-18 | ₹907.55 |
| Pivot | 2026-11-27 | ₹993.95 |
| Breakout | 2026-11-30 | ₹1,020.65 |
| Last close | 2026-12-07 | ₹1,101.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-09): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-09): up 68.8% from ₹579.15 (2026-02-02) to ₹977.55 (2026-09-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 6.2%, 5.0%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 82.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹898.65 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.1% over that pivot, to ₹989.10 on 2026-11-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹907.55 is 1.0% above the first base's pivot ₹898.65 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +100.7% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,020.65, +2.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-09 | Breakout on 2026-11-05 over the pivot ₹898.65 on volume -14.4% vs normal; last close ₹1,101.60, +22.6% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-08-11 | Breakout on 2026-08-26 over the pivot ₹904.00 on volume +142.3% vs normal; last close ₹1,101.60, +21.9% from the pivot | no | clear uptrend, second length, market new lows |
| Saucer with handle | 2025-09-18 | Breakout on 2026-08-03 over the pivot ₹825.65 on volume +24.7% vs normal; last close ₹1,101.60, +33.4% from the pivot | no | saucer shallow, vs market, handle length, above 10wk, no wedge, breakout volume |
| Flat base | 2026-05-15 | Breakout on 2026-08-03 over the pivot ₹825.65 on volume +24.7% vs normal; last close ₹1,101.60, +33.4% from the pivot | no | clear uptrend, breakout volume |
| Double bottom | 2026-06-19 | Breakout on 2026-07-31 over the pivot ₹807.25 on volume +25.0% vs normal; last close ₹1,101.60, +36.5% from the pivot | no | depth, vs market, base length, breakout volume |
| Double bottom | 2026-05-15 | Breakout on 2026-07-20 over the pivot ₹785.30 on volume +111.7% vs normal; last close ₹1,101.60, +40.3% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-04-10 | Breakout on 2026-04-27 over the pivot ₹767.10 on volume -22.8% vs normal; last close ₹1,101.60, +43.6% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2025-12-15 | Breakout on 2026-04-09 over the pivot ₹713.95 on volume +0.6% vs normal; last close ₹1,101.60, +54.3% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, breakout volume |
| Base on top of base | 2026-02-12 | Breakout on 2026-04-09 over the pivot ₹713.95 on volume +0.6% vs normal; last close ₹1,101.60, +54.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume |
| Cup with handle | 2026-02-26 | Breakout on 2026-03-27 over the pivot ₹679.90 on volume +44.4% vs normal; last close ₹1,101.60, +62.0% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-02-26 | Breakout on 2026-03-27 over the pivot ₹679.90 on volume +44.4% vs normal; last close ₹1,101.60, +62.0% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Flat base | 2025-12-15 | Breakout on 2026-02-12 over the pivot ₹701.00 on volume +5.2% vs normal; last close ₹1,101.60, +57.1% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
