# HEXT — Hexaware Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-28 over the pivot ₹578.90 on volume +760.8% vs normal; last close ₹490.65, -15.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/HEXT.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -33.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹490.65 | ₹807.75 | ₹400.20 | 39.3% | ₹517.23 | ₹525.13 | 1,352,218 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-13 | ₹566.20 |
| top +2% | 2026-07-13 | ₹574.95 |
| 2nd base low | 2026-07-24 | ₹532.00 |
| Pivot | 2026-07-14 | ₹578.90 |
| Breakout | 2026-07-28 | ₹593.15 |
| Last close | 2026-12-07 | ₹490.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-02): the left peak is 38.6% under the year's high ₹900.00 (2025-07-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-02): up 38.1% from ₹400.20 (2026-03-12) to ₹552.50 (2026-06-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 5.9%, 7.7%, 13.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 15.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-13 over ₹563.75 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.0% over that pivot, to ₹574.95 on 2026-07-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹532.00 is 5.6% under the first base's pivot ₹563.75 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-28 the stock did not close at a 52-week high; the Nifty 500 stood 4.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +760.8% against the 50-day average on 2026-07-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹593.15, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹563.75 on volume -10.7% vs normal; last close ₹490.65, -13.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹563.75 on volume -10.7% vs normal; last close ₹490.65, -13.0% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume |
| Flat base | 2026-04-17 | Breakout on 2026-05-19 over the pivot ₹507.00 on volume +152.4% vs normal; last close ₹490.65, -3.2% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
