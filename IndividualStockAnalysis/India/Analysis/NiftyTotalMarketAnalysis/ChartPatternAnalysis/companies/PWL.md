# PWL — Physicswallah Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹141.97 is 2.7% above the last close ₹138.29.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout.

![weekly chart](../charts/PWL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹138.29 | ₹159.43 | ₹77.72 | 13.3% | ₹133.33 | ₹127.21 | 10,384,687 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-09 | ₹144.90 | |
| Cup low | 2026-10-23 | ₹117.42 | 19.0% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹141.97 | 2.0% below the left peak |
| Handle low | 2026-12-03 | ₹134.40 | 5.3% below the pivot |
| Last close | 2026-12-07 | ₹138.29 | -2.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.6% under the year's high ₹161.99 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.4% from ₹77.72 (2026-03-04) to ₹144.90 (2026-10-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 10.2%, 7.1%, 9.7%, 7.8%, 7.5%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.0% from the left peak ₹144.90 (2026-10-09) to the low ₹117.42 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.0% against the Nifty 500's 3.8% over the same weeks: 5.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹126.58) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.9 months, 2026-10-09 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹134.40 on 2026-12-03, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹134.40 against the base's midpoint ₹131.16 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹134.40 against the 10-week average ₹131.44 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.3% from the pivot ₹141.97 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹141.97 is 2.0% below the left peak ₹144.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-22 | 15.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-15 | 24.5% | Cup without a handle: the right side ran past the left peak ₹118.90 on 2026-06-19 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-07-08 | 10.7% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
