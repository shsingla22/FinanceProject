# EMUDHRA — EMUDHRA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-15 over the pivot ₹565.00 on volume +473.8% vs normal; last close ₹464.75, -17.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/EMUDHRA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 806). It ranks 806 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹464.75 | ₹681.60 | ₹314.00 | 31.8% | ₹417.04 | ₹474.32 | 860,724 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-04 | ₹514.00 |
| top +14% | 2026-08-18 | ₹565.00 |
| 2nd base low | 2026-09-11 | ₹489.00 |
| Pivot | 2026-08-18 | ₹565.00 |
| Breakout | 2026-09-15 | ₹592.85 |
| Last close | 2026-12-07 | ₹464.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-07): the left peak is 34.6% under the year's high ₹836.55 (2025-07-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-07): up 50.2% from ₹364.55 (2026-03-30) to ₹547.45 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 10.4%, 5.5%, 8.5%, 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 90.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-04 over ₹494.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.4% over that pivot, to ₹565.00 on 2026-08-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹489.00 is 1.0% under the first base's pivot ₹494.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-09-11) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-15 the stock did not close at a 52-week high; the Nifty 500 stood 6.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +473.8% against the 50-day average on 2026-09-15 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹592.85, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-08-04 over the pivot ₹494.00 on volume +124.6% vs normal; last close ₹464.75, -5.9% from the pivot | no | clear uptrend, vs market, shakeout, upper half, above 10wk, no wedge |
| Flat base | 2026-07-10 | Breakout on 2026-08-04 over the pivot ₹494.00 on volume +124.6% vs normal; last close ₹464.75, -5.9% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
