# RAYMONDREL — RAYMOND REALTY LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-07-13 over the pivot ₹717.70 on volume -5.5% vs normal; last close ₹625.50, -12.8% from the pivot (the same base also meets the high tight flag rules).** Does not qualify — fails clear uptrend, second length, market new lows, breakout volume.

![weekly chart with the general market](../charts/RAYMONDREL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 860). It ranks 860 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +23.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹625.50 | ₹741.95 | ₹349.00 | 15.7% | ₹612.16 | ₹617.12 | 1,291,027 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-19 | ₹633.60 |
| top +7% | 2026-06-22 | ₹672.20 |
| 2nd base low | 2026-06-25 | ₹617.10 |
| Pivot | 2026-07-06 | ₹717.70 |
| Breakout | 2026-07-13 | ₹722.75 |
| Last close | 2026-12-07 | ₹625.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 35.7% under the year's high ₹1,050.00 (2025-07-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 93.4% from ₹349.00 (2026-03-16) to ₹675.00 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 6.6%; the stock's usual weekly range 10.9%); ranges 11.5%, 13.4%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 87.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-19 over ₹626.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.3% over that pivot, to ₹672.20 on 2026-06-22 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹617.10 is 1.5% under the first base's pivot ₹626.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-07-13 the stock did not close at a 52-week high; the Nifty 500 stood 3.1% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -5.5% against the 50-day average on 2026-07-13 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹722.75, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-06-22 over the pivot ₹643.85 on volume +40.4% vs normal; last close ₹625.50, -2.9% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, no wedge |
| Double bottom | 2026-05-07 | Breakout on 2026-06-19 over the pivot ₹626.50 on volume -30.7% vs normal; last close ₹625.50, -0.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-06 over the pivot ₹483.00 on volume +3256.6% vs normal; last close ₹625.50, +29.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-01-02 | Breakout on 2026-04-16 over the pivot ₹449.85 on volume +13.3% vs normal; last close ₹625.50, +39.0% from the pivot | no | clear uptrend, prior uptrend, middle, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
