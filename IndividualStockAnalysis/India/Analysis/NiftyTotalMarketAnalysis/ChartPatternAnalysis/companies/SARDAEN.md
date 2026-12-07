# SARDAEN — Sarda Energy and Minerals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-27 over the pivot ₹538.00 on volume +1434.8% vs normal; last close ₹459.75, -14.5% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge.

![weekly chart](../charts/SARDAEN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹459.75 | ₹624.00 | ₹424.05 | 26.3% | ₹460.12 | ₹496.49 | 266,002 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-12-26 | ₹538.00 | |
| Cup low | 2026-01-21 | ₹453.10 | 15.8% below the peak |
| Handle starts (the pivot) | 2026-02-05 | ₹538.00 | 0.0% below the left peak |
| Handle low | 2026-02-09 | ₹490.00 | 8.9% below the pivot |
| Breakout | 2026-02-27 | ₹551.60 | volume 6,578,962 |
| Last close | 2026-12-07 | ₹459.75 | -14.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹639.75 (2025-09-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.7% from ₹396.60 (2025-04-07) to ₹538.00 (2025-12-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 13.4%, 6.5%, 5.2%, 9.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-01) traded 60.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 15.8% from the left peak ₹538.00 (2025-12-26) to the low ₹453.10 (2026-01-21) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 15.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.8% against the Nifty 500's 5.2% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 7 weekly closes (42.9%) in its lower third (≤ ₹481.40) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2025-12-26 to 2026-02-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-02-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹490.00 on 2026-02-09, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹490.00 against the base's midpoint ₹495.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹490.00 against the 10-week average ₹501.78 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.9% from the pivot ₹538.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹538.00 is 0.0% below the left peak ₹538.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +1434.8% against the 50-day average on 2026-02-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹551.60, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-03-06 | 11.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-28 | 17.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-09-10 | 11.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
