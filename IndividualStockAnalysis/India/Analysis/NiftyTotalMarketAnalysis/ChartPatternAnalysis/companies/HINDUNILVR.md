# HINDUNILVR — Hindustan Unilever Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-19 over the pivot ₹2,027.00 on volume +94.7% vs normal; last close ₹2,227.90, +9.9% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded, shakeout, upper half, no wedge.

![weekly chart](../charts/HINDUNILVR.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,227.90 | ₹2,479.60 | ₹1,758.20 | 10.2% | ₹2,002.43 | ₹2,053.07 | 1,915,300 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-03 | ₹2,239.30 | |
| Cup low | 2026-10-27 | ₹1,758.20 | 21.5% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹2,027.00 | 9.5% below the left peak |
| Handle low | 2026-11-13 | ₹1,961.00 | 3.3% below the pivot |
| Breakout | 2026-11-19 | ₹2,074.20 | volume 2,965,493 |
| Last close | 2026-12-07 | ₹2,227.90 | +9.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.2% under the year's high ₹2,705.18 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.7% from ₹2,022.50 (2026-04-02) to ₹2,239.30 (2026-07-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.7%; the stock's usual weekly range 4.4%); ranges 7.5%, 3.3%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 52.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.5% from the left peak ₹2,239.30 (2026-07-03) to the low ₹1,758.20 (2026-10-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.5% against the Nifty 500's 10.0% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 19 weekly closes (26.3%) in its lower third (≤ ₹1,918.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-03 to 2026-11-19 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,961.00 on 2026-11-13, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 81.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,961.00 against the base's midpoint ₹1,998.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,961.00 against the 10-week average ₹1,905.76 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.3% from the pivot ₹2,027.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,027.00 is 9.5% below the left peak ₹2,239.30 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +94.7% against the 50-day average on 2026-11-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹2,074.20, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 14.4% | Base failed — the handle broke the cup's low | no | prior uptrend, vs market, upper half, above 10wk |
| 2026-02-12 | 18.4% | Handle stalled — no breakout in twelve weeks | no | prior uptrend, handle length, upper half, above 10wk, handle drop |
| 2026-04-22 | 14.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
