# MEDANTA — Global Health Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-23 over the pivot ₹1,377.00 on volume +190.7% vs normal; last close ₹1,507.20, +9.5% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/MEDANTA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +21.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,507.20 | ₹1,544.00 | ₹956.00 | 2.4% | ₹1,378.47 | ₹1,369.18 | 393,552 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-22 | ₹1,288.10 |
| top +5% | 2026-07-02 | ₹1,352.00 |
| 2nd base low | 2026-07-08 | ₹1,295.90 |
| Pivot | 2026-07-22 | ₹1,377.00 |
| Breakout | 2026-07-23 | ₹1,378.20 |
| Last close | 2026-12-07 | ₹1,507.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-15): the left peak is 12.3% under the year's high ₹1,456.50 (2025-08-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-15): up 33.7% from ₹956.00 (2026-03-30) to ₹1,278.00 (2026-05-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.6%; the stock's usual weekly range 6.1%); ranges 4.8%, 5.5%, 2.7%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-03) traded 88.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-06-22 over ₹1,284.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.3% over that pivot, to ₹1,352.00 on 2026-07-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,295.90 is 0.9% above the first base's pivot ₹1,284.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-23 the stock did not close at a 52-week high; the Nifty 500 stood 4.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +190.7% against the 50-day average on 2026-07-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,378.20, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-11 | Breakout on 2026-06-22 over the pivot ₹1,284.00 on volume +54.6% vs normal; last close ₹1,507.20, +17.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-01-06 | Breakout on 2026-05-07 over the pivot ₹1,189.70 on volume +7.9% vs normal; last close ₹1,507.20, +26.7% from the pivot | no | clear uptrend, prior uptrend, second bottom, breakout volume |
| Flat base | 2026-02-18 | Breakout on 2026-05-07 over the pivot ₹1,191.20 on volume +7.9% vs normal; last close ₹1,507.20, +26.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
