# RRKABEL — R R Kabel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-19 over the pivot ₹2,870.00 on volume -3.7% vs normal; last close ₹1,652.50, -42.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/RRKABEL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +17.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,652.50 | ₹2,983.80 | ₹1,281.30 | 44.6% | ₹2,033.78 | ₹2,308.23 | 560,243 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-05 | ₹2,793.00 |
| top +1% | 2026-08-05 | ₹2,815.00 |
| 2nd base low | 2026-08-17 | ₹2,708.30 |
| Pivot | 2026-08-18 | ₹2,870.00 |
| Breakout | 2026-08-19 | ₹2,898.80 |
| Last close | 2026-12-07 | ₹1,652.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-29): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-29): up 118.8% from ₹1,165.00 (2025-08-29) to ₹2,549.00 (2026-06-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 7.8%, 4.3%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 57.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-05 over ₹2,775.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.4% over that pivot, to ₹2,815.00 on 2026-08-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,708.30 is 2.4% under the first base's pivot ₹2,775.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-19 the stock closed at a 52-week high; the Nifty 500 stood 3.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -3.7% against the 50-day average on 2026-08-19 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,898.80, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-29 | Breakout on 2026-08-05 over the pivot ₹2,775.00 on volume +59.2% vs normal; last close ₹1,652.50, -40.5% from the pivot — since fallen below the base's last low | no | flat depth, sideways |
| Base on top of base | 2026-05-14 | Breakout on 2026-05-29 over the pivot ₹2,049.00 on volume +199.4% vs normal; last close ₹1,652.50, -19.4% from the pivot — since fallen below the base's last low | no | short advance, second length, market new lows |
| Base on top of base | 2025-12-22 | Breakout on 2026-04-28 over the pivot ₹1,578.20 on volume +646.4% vs normal; last close ₹1,652.50, +4.7% from the pivot (the same base also meets the base on top of base and flat base rules) | no | on top |
| Double bottom | 2026-02-27 | Breakout on 2026-04-16 over the pivot ₹1,446.90 on volume +90.1% vs normal; last close ₹1,652.50, +14.2% from the pivot | no | base length |
| Cup with handle | 2025-12-22 | Breakout on 2026-02-24 over the pivot ₹1,499.00 on volume +313.5% vs normal; last close ₹1,652.50, +10.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Base on top of base | 2025-10-29 | Breakout on 2025-12-22 over the pivot ₹1,523.80 on volume +100.5% vs normal; last close ₹1,652.50, +8.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2025-11-03 | Breakout on 2025-12-15 over the pivot ₹1,441.60 on volume -28.7% vs normal; last close ₹1,652.50, +14.6% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
