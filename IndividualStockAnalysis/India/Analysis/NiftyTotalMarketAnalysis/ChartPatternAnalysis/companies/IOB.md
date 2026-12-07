# IOB — Indian Overseas Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹33.04 is 10.4% above the last close ₹29.94.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk.

![weekly chart](../charts/IOB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹29.94 | ₹39.38 | ₹28.32 | 24.0% | ₹30.44 | ₹32.42 | 5,675,562 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-17 | ₹36.53 | |
| Cup low | 2026-10-26 | ₹28.32 | 22.5% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹33.04 | 9.6% below the left peak |
| Handle low | 2026-12-04 | ₹29.67 | 10.2% below the pivot |
| Last close | 2026-12-07 | ₹29.94 | -9.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.6% under the year's high ₹41.80 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.1% from ₹31.20 (2026-03-30) to ₹36.53 (2026-06-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 7.5%, 6.2%, 6.9%, 6.0%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 64.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.5% from the left peak ₹36.53 (2026-06-17) to the low ₹28.32 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 10.0% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 22 weekly closes (27.3%) in its lower third (≤ ₹31.06) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.7 months, 2026-06-17 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹29.67 on 2026-12-04, 5.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 126.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹29.67 against the base's midpoint ₹32.42 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹29.67 against the 10-week average ₹30.48 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.2% from the pivot ₹33.04 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹33.04 is 9.6% below the left peak ₹36.53 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 19.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |
| 2026-01-05 | 11.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, base length, upper half, above 10wk, handle drop |
| 2026-02-25 | 15.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk |
| 2026-04-29 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, handle length, upper half, above 10wk, handle drop |
| 2026-11-11 | 10.2% | Cup forming — right side not yet recovered: 9.4% below the left peak, 10.2% deep so far | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
