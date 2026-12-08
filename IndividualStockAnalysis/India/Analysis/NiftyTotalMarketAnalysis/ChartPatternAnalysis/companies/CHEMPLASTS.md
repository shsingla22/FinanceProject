# CHEMPLASTS — CHEMPLAST SANMAR LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-09 over the pivot ₹235.90 on volume +1545.9% vs normal; last close ₹299.60, +27.0% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/CHEMPLASTS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,005). It ranks 1,005 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹299.60 | ₹338.95 | ₹161.00 | 11.6% | ₹232.63 | ₹207.94 | 881,544 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-22 | ₹198.67 |
| top +20% | 2026-10-07 | ₹235.90 |
| 2nd base low | 2026-10-26 | ₹179.69 |
| Pivot | 2026-10-07 | ₹235.90 |
| Breakout | 2026-11-09 | ₹237.83 |
| Last close | 2026-12-07 | ₹299.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-23): the left peak is 54.2% under the year's high ₹477.75 (2025-07-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-23): up 13.3% from ₹193.11 (2026-06-11) to ₹218.70 (2026-07-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 20.7%, 9.1%, 17.3%, 15.4%, 14.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 29.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25, 2026-10-09); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-22 over ₹196.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.8% over that pivot, to ₹235.90 on 2026-10-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹179.69 is 8.8% under the first base's pivot ₹196.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-09 the stock did not close at a 52-week high; the Nifty 500 stood 2.2% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +1545.9% against the 50-day average on 2026-11-09 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹237.83, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-23 | Breakout on 2026-09-22 over the pivot ₹196.95 on volume +806.4% vs normal; last close ₹299.60, +52.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Flat base | 2025-12-22 | Breakout on 2026-02-10 over the pivot ₹287.25 on volume +614.9% vs normal; last close ₹299.60, +4.3% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
