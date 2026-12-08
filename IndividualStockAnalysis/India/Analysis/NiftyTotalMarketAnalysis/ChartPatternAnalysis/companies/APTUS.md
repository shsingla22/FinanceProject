# APTUS — Aptus Value Housing Finance India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-16 over the pivot ₹298.95 on volume +1.0% vs normal; last close ₹175.92, -41.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/APTUS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -37.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹175.92 | ₹309.00 | ₹171.32 | 43.1% | ₹191.97 | ₹239.02 | 4,066,914 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-30 | ₹278.85 |
| top +6% | 2026-07-02 | ₹295.00 |
| 2nd base low | 2026-07-09 | ₹274.85 |
| Pivot | 2026-07-13 | ₹298.95 |
| Breakout | 2026-07-16 | ₹299.95 |
| Last close | 2026-12-07 | ₹175.92 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 19.3% under the year's high ₹364.00 (2025-08-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 52.3% from ₹193.03 (2026-03-30) to ₹293.90 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 10.0%, 5.3%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 57.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-30 over ₹277.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.1% over that pivot, to ₹295.00 on 2026-07-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹274.85 is 1.1% under the first base's pivot ₹277.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-16 the stock did not close at a 52-week high; the Nifty 500 stood 3.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +1.0% against the 50-day average on 2026-07-16 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹299.95, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-06-30 over the pivot ₹277.95 on volume +85.5% vs normal; last close ₹175.92, -36.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
