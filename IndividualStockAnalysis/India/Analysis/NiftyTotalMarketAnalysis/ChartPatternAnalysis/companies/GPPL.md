# GPPL — Gujarat Pipavav Port Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹181.89 is 10.0% above the last close ₹165.34.** Does not qualify — fails base length, above 10wk.

![weekly chart](../charts/GPPL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹165.34 | ₹200.09 | ₹141.55 | 17.4% | ₹167.91 | ₹160.66 | 1,309,762 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-10 | ₹184.88 | |
| Cup low | 2026-03-30 | ₹141.55 | 23.4% below the peak |
| Handle starts (the pivot) | 2026-11-19 | ₹181.89 | 1.6% below the left peak |
| Handle low | 2026-12-07 | ₹165.00 | 9.3% below the pivot |
| Last close | 2026-12-07 | ₹165.34 | -9.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.6% under the year's high ₹200.09 (2026-01-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.9% from ₹122.50 (2025-03-03) to ₹184.88 (2026-02-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.6%, 6.0%, 6.2%, 4.7%, 7.6%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 48.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-29, 2026-08-14, 2026-08-28); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.4% from the left peak ₹184.88 (2026-02-10) to the low ₹141.55 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 13.7% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 13 weekly closes (46.2%) in its lower third (≤ ₹155.99) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 9.9 months, 2026-02-10 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹165.00 on 2026-12-07, 5.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 51.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹165.00 against the base's midpoint ₹163.22 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹165.00 against the 10-week average ₹167.91 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.3% from the pivot ₹181.89 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹181.89 is 1.6% below the left peak ₹184.88 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2024-12-03 | 39.7% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-01-08 | 11.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-29 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-10-14 | 13.5% | Handle forming for 12 sessions; pivot ₹181.89 is 10.0% above the last close ₹165.34 | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
