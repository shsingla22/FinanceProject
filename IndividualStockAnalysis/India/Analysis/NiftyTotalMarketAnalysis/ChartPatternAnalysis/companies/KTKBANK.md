# KTKBANK — Karnataka Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-11 over the pivot ₹345.90 on volume +277.1% vs normal; last close ₹321.75, -7.0% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/KTKBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +51.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹321.75 | ₹370.80 | ₹175.32 | 13.2% | ₹326.06 | ₹305.48 | 2,060,394 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹285.55 |
| top +19% | 2026-08-20 | ₹337.90 |
| 2nd base low | 2026-10-26 | ₹288.00 |
| Pivot | 2026-09-04 | ₹345.90 |
| Breakout | 2026-11-11 | ₹349.50 |
| Last close | 2026-12-07 | ₹321.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-04): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-04): up 62.8% from ₹169.12 (2025-08-28) to ₹275.30 (2026-05-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 4.1%, 5.6%, 12.7%, 9.0%, 9.3%, 13.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 71.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-21, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-27 over ₹284.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.6% over that pivot, to ₹337.90 on 2026-08-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹288.00 is 1.1% above the first base's pivot ₹284.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 56 sessions (11.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-11 the stock closed at a 52-week high; the Nifty 500 stood 1.3% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +277.1% against the 50-day average on 2026-11-11 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹349.50, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-17 | Second base forming for 14 sessions; pivot ₹370.80 is 15.2% above the last close ₹321.75 | no | second length, market new lows |
| Double bottom | 2026-09-04 | Breakout on 2026-11-11 over the pivot ₹343.05 on volume +277.1% vs normal; last close ₹321.75, -6.2% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, handle drop |
| Flat base | 2026-05-04 | Breakout on 2026-07-27 over the pivot ₹284.90 on volume +43.5% vs normal; last close ₹321.75, +12.9% from the pivot | no | flat depth |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹238.95 on volume +98.8% vs normal; last close ₹321.75, +34.7% from the pivot | no | second length |
| Base on top of base | 2025-11-25 | Breakout on 2026-03-11 over the pivot ₹224.03 on volume +245.1% vs normal; last close ₹321.75, +43.6% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2026-01-02 | Breakout on 2026-03-05 over the pivot ₹209.70 on volume +237.8% vs normal; last close ₹321.75, +53.4% from the pivot | no | vs market, base length |
| Base on top of base | 2026-02-09 | Breakout on 2026-03-05 over the pivot ₹209.70 on volume +237.8% vs normal; last close ₹321.75, +53.4% from the pivot | no | second length, market new lows |
| Double bottom | 2026-01-02 | Breakout on 2026-02-04 over the pivot ₹194.50 on volume -41.8% vs normal; last close ₹321.75, +65.4% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
