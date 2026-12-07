# BANCOINDIA — Banco Products (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-17 over the pivot ₹697.90 on volume +521.1% vs normal; last close ₹700.35, +0.4% from the pivot.** Does not qualify — fails clear uptrend, rounded, shakeout.

![weekly chart](../charts/BANCOINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹700.35 | ₹757.00 | ₹502.00 | 7.5% | ₹648.94 | ₹642.96 | 338,337 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-06 | ₹693.60 | |
| Cup low | 2026-10-23 | ₹545.00 | 21.4% below the peak |
| Handle starts (the pivot) | 2026-11-08 | ₹697.90 | -0.6% below the left peak |
| Handle low | 2026-11-09 | ₹643.30 | 7.8% below the pivot |
| Breakout | 2026-11-17 | ₹700.40 | volume 1,687,356 |
| Last close | 2026-12-07 | ₹700.35 | +0.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.2% under the year's high ₹879.80 (2025-10-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.2% from ₹502.00 (2026-03-30) to ₹693.60 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 18.1%, 7.4%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 37.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 1 such down week(s) (2026-11-13) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.4% from the left peak ₹693.60 (2026-08-06) to the low ₹545.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 9.8% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 14 weekly closes (28.6%) in its lower third (≤ ₹594.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-06 to 2026-11-17 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹643.30 on 2026-11-09, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 1150.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹643.30 against the base's midpoint ₹619.30 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹643.30 against the 10-week average ₹608.01 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹697.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹697.90 is -0.6% ABOVE the left peak ₹693.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +521.1% against the 50-day average on 2026-11-17 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹700.40, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-11 | 28.8% | Breakout on 2026-05-29 over the pivot ₹652.60 on volume +1060.8% vs normal; last close ₹700.35, +7.3% from the pivot | no | clear uptrend, upper half, above 10wk, no wedge, handle drop |
| 2026-07-03 | 17.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-09-09 | 10.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
