# SYNCOMF — SYNCOM FORMU (I) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-09-22 over the pivot ₹20.38 on volume +14.0% vs normal; last close ₹30.53, +49.8% from the pivot.** Does not qualify — fails clear uptrend, market pullbacks, breakout volume.

![weekly chart with the general market](../charts/SYNCOMF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,199). It ranks 1,199 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +96.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹30.53 | ₹30.98 | ₹10.21 | 1.5% | ₹23.33 | ₹18.52 | 34,604,453 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-06-15 | ₹14.95 |
| −14% | 2026-07-24 | ₹12.79 |
| high 2 | 2026-08-12 | ₹17.20 |
| −14% | 2026-08-14 | ₹14.80 |
| high 3 | 2026-08-28 | ₹20.38 |
| −18% | 2026-09-16 | ₹16.61 |
| Pivot | 2026-08-28 | ₹20.38 |
| Breakout | 2026-09-22 | ₹20.40 |
| Last close | 2026-12-07 | ₹30.53 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹22.64 (2025-06-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.4% from ₹10.21 (2026-03-30) to ₹14.95 (2026-06-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 18.2%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 16.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-28, 2026-09-04); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 14.4% (2026-06-15 → 2026-07-24); 14.0% (2026-08-12 → 2026-08-14); 18.5% (2026-08-28 → 2026-09-16) | ✅ pass |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹12.79 → ₹14.80 → ₹16.61 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +0.1%; -0.3%; -4.2% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a cup with handle broke out on 2026-05-25, -1.3% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 13.8 weeks | ✅ pass |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +14.0% against the 50-day average on 2026-09-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹20.40, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-10 | Breakout on 2026-05-25 over the pivot ₹15.14 on volume +1128.7% vs normal; last close ₹30.53, +101.7% from the pivot | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
