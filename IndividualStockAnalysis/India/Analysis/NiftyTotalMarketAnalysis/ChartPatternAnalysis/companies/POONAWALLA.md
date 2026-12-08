# POONAWALLA — Poonawalla Fincorp Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-18 over the pivot ₹476.35 on volume +486.4% vs normal; last close ₹507.00, +6.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/POONAWALLA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +4.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹507.00 | ₹532.30 | ₹361.20 | 4.8% | ₹474.26 | ₹458.25 | 3,092,733 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹511.90 | 2026-08-14 | ₹511.90 |
| 1st bottom | 2026-09-01 | ₹454.90 |
| middle of the W | 2026-09-04 | ₹476.35 |
| 2nd bottom -5.9% | 2026-09-16 | ₹428.10 |
| Pivot | 2026-09-04 | ₹476.35 |
| Breakout | 2026-09-18 | ₹479.40 |
| Last close | 2026-12-07 | ₹507.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.3% under the year's high ₹570.40 (2025-10-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.7% from ₹361.20 (2026-03-30) to ₹511.90 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 68.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.4% from the peak ₹511.90 (2026-08-14) to the low ₹428.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.4% against the Nifty 500's 4.8% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-08-14 to 2026-09-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹428.10 (2026-09-16) is -5.9% against the first ₹454.90 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹476.35 (2026-09-04) is 6.9% below the peak ₹511.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹476.35 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +486.4% against the 50-day average on 2026-09-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹479.40, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-13 | Breakout on 2026-08-06 over the pivot ₹489.00 on volume +67.1% vs normal; last close ₹507.00, +3.7% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-13 over the pivot ₹480.90 on volume -55.7% vs normal; last close ₹507.00, +5.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-07-06 over the pivot ₹468.30 on volume +34.0% vs normal; last close ₹507.00, +8.3% from the pivot | no | clear uptrend, rounded, handle length, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Double bottom | 2026-02-11 | Breakout on 2026-07-06 over the pivot ₹468.30 on volume +34.0% vs normal; last close ₹507.00, +8.3% from the pivot | no | clear uptrend, second bottom, breakout volume |
| Double bottom | 2025-12-01 | Breakout on 2025-12-29 over the pivot ₹473.10 on volume -50.4% vs normal; last close ₹507.00, +7.2% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
