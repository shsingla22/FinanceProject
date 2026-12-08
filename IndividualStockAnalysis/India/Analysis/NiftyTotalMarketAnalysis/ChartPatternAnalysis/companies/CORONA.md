# CORONA — CORONA Remedies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-04 over the pivot ₹2,294.00 on volume +119.2% vs normal; last close ₹2,575.40, +12.3% from the pivot (the same base also meets the base on top of base and flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/CORONA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +79.0%, Nifty 500 +2.2%, Nifty Microcap 250 +11.8%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,575.40 | ₹2,719.30 | ₹1,336.60 | 5.3% | ₹2,257.94 | ₹2,087.12 | 119,304 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-19 | ₹1,868.60 |
| top +11% | 2026-07-03 | ₹2,075.90 |
| 2nd base low | 2026-10-13 | ₹1,941.50 |
| Pivot | 2026-11-03 | ₹2,294.00 |
| Breakout | 2026-11-04 | ₹2,405.80 |
| Last close | 2026-12-07 | ₹2,575.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-12): the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-12): up 45.8% from ₹1,336.60 (2025-12-23) to ₹1,949.40 (2026-05-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.6%, 5.4%, 6.3%, 4.0%, 10.5%, 18.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 21.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-09-11); 1 such down week(s) (2026-08-07) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-19 over ₹1,864.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.4% over that pivot, to ₹2,075.90 on 2026-07-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,941.50 is 4.2% above the first base's pivot ₹1,864.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 85 sessions (17.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-04 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +119.2% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,405.80, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-09 | Breakout on 2026-12-07 over the pivot ₹2,439.00 on volume +3065.5% vs normal; last close ₹2,575.40, +5.6% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-11-04 | Second base forming for 23 sessions; pivot ₹2,719.30 is 5.6% above the last close ₹2,575.40 | no | market new lows |
| Double bottom | 2026-08-04 | Breakout on 2026-09-09 over the pivot ₹2,192.80 on volume +707.9% vs normal; last close ₹2,575.40, +17.4% from the pivot | no | depth, vs market, base length |
| Double bottom | 2026-05-12 | Breakout on 2026-06-19 over the pivot ₹1,864.00 on volume -17.1% vs normal; last close ₹2,575.40, +38.2% from the pivot | no | vs market, base length, breakout volume |
| Double bottom | 2026-03-10 | Breakout on 2026-04-20 over the pivot ₹1,666.90 on volume +113.5% vs normal; last close ₹2,575.40, +54.5% from the pivot | no | base length |
| Flat base | 2026-01-19 | Breakout on 2026-02-09 over the pivot ₹1,560.00; last close ₹2,575.40, +65.1% from the pivot | no | flat length |
| Ascending base | 2025-12-15 | Breakout on 2026-02-09 over the pivot ₹1,541.00; last close ₹2,575.40, +67.1% from the pivot | no | three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
