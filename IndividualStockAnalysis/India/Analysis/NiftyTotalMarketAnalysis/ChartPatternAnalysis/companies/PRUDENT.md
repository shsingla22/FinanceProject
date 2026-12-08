# PRUDENT — Prudent Corporate Advisory Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-27 over the pivot ₹3,455.00 on volume +23.2% vs normal; last close ₹2,729.70, -21.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/PRUDENT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +11.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,729.70 | ₹4,105.50 | ₹2,121.00 | 33.5% | ₹2,920.99 | ₹3,036.24 | 39,558 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-28 | ₹3,089.50 |
| top +10% | 2026-08-03 | ₹3,385.10 |
| 2nd base low | 2026-08-06 | ₹3,232.50 |
| Pivot | 2026-08-20 | ₹3,455.00 |
| Breakout | 2026-08-27 | ₹3,473.50 |
| Last close | 2026-12-07 | ₹2,729.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-23): up 49.0% from ₹2,121.00 (2026-03-09) to ₹3,160.10 (2026-06-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.3%, 5.7%, 5.3%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 60.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31); 1 such down week(s) (2026-08-14) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-28 over ₹3,084.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.7% over that pivot, to ₹3,385.10 on 2026-08-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,232.50 is 4.8% above the first base's pivot ₹3,084.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-27 the stock closed at a 52-week high; the Nifty 500 stood 2.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +23.2% against the 50-day average on 2026-08-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,473.50, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-15 | Breakout on 2026-07-31 over the pivot ₹3,239.90 on volume +41.9% vs normal; last close ₹2,729.70, -15.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-06-23 | Breakout on 2026-07-28 over the pivot ₹3,084.90 on volume +260.0% vs normal; last close ₹2,729.70, -11.5% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹2,950.00 on volume +35.1% vs normal; last close ₹2,729.70, -7.5% from the pivot | no | clear uptrend, breakout volume |
| Double bottom | 2026-05-07 | Breakout on 2026-06-11 over the pivot ₹2,766.60 on volume +5.1% vs normal; last close ₹2,729.70, -1.3% from the pivot | no | clear uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
