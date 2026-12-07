# IRCON — IRCON International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹112.47 is 5.2% above the last close ₹106.93.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half.

![weekly chart](../charts/IRCON.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹106.93 | ₹186.44 | ₹95.76 | 42.6% | ₹105.95 | ₹119.64 | 5,235,648 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-11 | ₹118.99 | |
| Cup low | 2026-11-19 | ₹104.85 | 11.9% below the peak |
| Handle starts (the pivot) | 2026-11-27 | ₹112.47 | 5.5% below the left peak |
| Handle low | 2026-12-04 | ₹106.52 | 5.3% below the pivot |
| Last close | 2026-12-07 | ₹106.93 | -4.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.2% under the year's high ₹186.44 (2025-12-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.3% from ₹95.76 (2026-10-26) to ₹118.99 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.9%; the stock's usual weekly range 6.6%); ranges 5.1%, 4.8%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 66.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.9% from the left peak ₹118.99 (2026-11-11) to the low ₹104.85 (2026-11-19) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 1.0% over the same weeks: 12.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹109.56) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹106.52 on 2026-12-04, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹106.52 against the base's midpoint ₹111.92 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹106.52 against the 10-week average ₹106.28 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.3% from the pivot ₹112.47 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹112.47 is 5.5% below the left peak ₹118.99 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-26 | 19.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-07 | 41.8% | Cup forming — right side not yet recovered: 35.0% below the left peak, 41.8% deep so far | no | clear uptrend, vs market, base length |
| 2026-06-18 | 13.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-30 | 22.1% | Handle forming for 18 sessions; pivot ₹118.99 is 11.3% above the last close ₹106.93 | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
