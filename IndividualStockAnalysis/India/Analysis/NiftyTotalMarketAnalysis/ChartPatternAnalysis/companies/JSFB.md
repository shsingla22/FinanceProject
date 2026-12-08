# JSFB — Jana Small Finance Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-20 over the pivot ₹521.05 on volume +412.0% vs normal; last close ₹396.20, -24.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/JSFB.png)

**The market around it.** It ranks 788 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -11.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹396.20 | ₹606.95 | ₹330.00 | 34.7% | ₹420.73 | ₹480.49 | 623,349 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-04-21 | ₹433.10 |
| top +19% | 2026-04-28 | ₹494.00 |
| 2nd base low | 2026-05-05 | ₹429.95 |
| Pivot | 2026-07-16 | ₹521.05 |
| Breakout | 2026-07-20 | ₹531.60 |
| Last close | 2026-12-07 | ₹396.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-10): the left peak is 25.5% under the year's high ₹552.50 (2025-06-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-10): up 21.5% from ₹338.90 (2026-02-06) to ₹411.80 (2026-02-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.6%, 7.3%, 4.4%, 7.6%, 8.6%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 70.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-15, 2026-07-17); 1 such down week(s) (2026-06-05) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-04-21 over ₹413.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.4% over that pivot, to ₹494.00 on 2026-04-28 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹429.95 is 3.9% above the first base's pivot ₹413.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 56 sessions (11.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-20 the stock closed at a 52-week high; the Nifty 500 stood 3.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +412.0% against the 50-day average on 2026-07-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹531.60, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-27 | Breakout on 2026-07-13 over the pivot ₹480.80 on volume +48.5% vs normal; last close ₹396.20, -17.6% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹413.90 on volume +586.2% vs normal; last close ₹396.20, -4.3% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Ascending base | 2026-03-11 | Breakout on 2026-04-21 over the pivot ₹408.00 on volume +586.2% vs normal; last close ₹396.20, -2.9% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
