# JINDWORLD — JINDAL WORLDWIDE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-03 over the pivot ₹44.25 on volume +571.3% vs normal; last close ₹36.09, -18.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, short advance, market new lows.

![weekly chart with the general market](../charts/JINDWORLD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 868). It ranks 868 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +8.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹36.09 | ₹61.99 | ₹17.85 | 41.8% | ₹37.76 | ₹37.50 | 2,150,210 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-21 | ₹37.64 |
| top +20% | 2026-08-03 | ₹42.40 |
| 2nd base low | 2026-08-26 | ₹34.57 |
| Pivot | 2026-09-01 | ₹44.25 |
| Breakout | 2026-09-03 | ₹48.15 |
| Last close | 2026-12-07 | ₹36.09 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is 47.1% under the year's high ₹64.24 (2025-06-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 90.4% from ₹17.85 (2026-03-30) to ₹33.99 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.7%; the stock's usual weekly range 9.6%); ranges 12.3%, 11.3%, 5.3%, 10.8%, 34.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 6.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31, 2026-08-07, 2026-09-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-21 over ₹35.22 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +20.4% over that pivot, to ₹42.40 on 2026-08-03 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹34.57 is 1.8% under the first base's pivot ₹35.22 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-03 the stock closed at a 52-week high; the Nifty 500 stood 3.5% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +571.3% against the 50-day average on 2026-09-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹48.15, +8.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-10-09 | Breakout on 2026-08-03 over the pivot ₹40.40 on volume +904.2% vs normal; last close ₹36.09, -10.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, rounded, vs market, shakeout |
| High tight flag | 2026-05-27 | Breakout on 2026-07-21 over the pivot ₹35.22 on volume +1632.3% vs normal; last close ₹36.09, +2.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, pole gain, flag volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
