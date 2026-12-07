# GOKEX — Gokaldas Exports Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-18 over the pivot ₹774.00 on volume +573.9% vs normal; last close ₹779.30, +0.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/GOKEX.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹779.30 | ₹932.15 | ₹531.00 | 16.4% | ₹717.14 | ₹753.42 | 558,839 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-16 | ₹860.00 | |
| Cup low | 2026-03-23 | ₹541.30 | 37.1% below the peak |
| Handle starts (the pivot) | 2026-04-21 | ₹774.00 | 10.0% below the left peak |
| Handle low | 2026-06-11 | ₹650.25 | 16.0% below the pivot |
| Breakout | 2026-06-18 | ₹784.10 | volume 3,749,945 |
| Last close | 2026-12-07 | ₹779.30 | +0.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.9% under the year's high ₹1,060.00 (2025-05-16) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.0% from ₹531.00 (2026-01-27) to ₹860.00 (2026-02-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.0%; the stock's usual weekly range 9.9%); ranges 7.9%, 8.1%, 6.2%, 8.1%, 5.8%, 17.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 62.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-19); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 37.1% from the left peak ₹860.00 (2026-02-16) to the low ₹541.30 (2026-03-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 37.1% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.1% against the Nifty 500's 12.6% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 10 weekly closes (60.0%) in its lower third (≤ ₹647.53) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-02-16 to 2026-06-18 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 40 sessions (8.0 weeks) from 2026-04-21 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹650.25 on 2026-06-11, 9.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 16.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹650.25 against the base's midpoint ₹700.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹650.25 against the 10-week average ₹697.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 16.0% from the pivot ₹774.00 (a big cup: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹774.00 is 10.0% below the left peak ₹860.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +573.9% against the 50-day average on 2026-06-18 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹784.10, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-20 | 44.4% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| 2026-04-21 | 13.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-07-02 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
