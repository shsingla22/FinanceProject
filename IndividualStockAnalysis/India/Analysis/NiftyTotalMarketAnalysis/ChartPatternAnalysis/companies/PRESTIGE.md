# PRESTIGE — Prestige Estates Projects Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-01 over the pivot ₹1,580.60 on volume +118.7% vs normal; last close ₹1,752.80, +10.9% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/PRESTIGE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +5.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,752.80 | ₹1,891.90 | ₹1,090.00 | 7.3% | ₹1,603.90 | ₹1,560.07 | 813,304 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹1,472.50 |
| top +7% | 2026-06-16 | ₹1,527.90 |
| 2nd base low | 2026-06-19 | ₹1,473.00 |
| Pivot | 2026-06-23 | ₹1,580.60 |
| Breakout | 2026-07-01 | ₹1,625.30 |
| Last close | 2026-12-07 | ₹1,752.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-08): the left peak is 16.5% under the year's high ₹1,814.00 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-08): up 39.0% from ₹1,090.00 (2026-04-02) to ₹1,514.70 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 9.5%, 5.6%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-19) traded 108.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-15 over ₹1,434.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.5% over that pivot, to ₹1,527.90 on 2026-06-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,473.00 is 2.7% above the first base's pivot ₹1,434.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-01 the stock did not close at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +118.7% against the 50-day average on 2026-07-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,625.30, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹1,514.70 on volume +36.1% vs normal; last close ₹1,752.80, +15.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,434.00 on volume +16.6% vs normal; last close ₹1,752.80, +22.2% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹1,434.00 on volume +16.6% vs normal; last close ₹1,752.80, +22.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Cup with handle | 2026-02-09 | Breakout on 2026-04-29 over the pivot ₹1,423.60 on volume -63.3% vs normal; last close ₹1,752.80, +23.1% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
