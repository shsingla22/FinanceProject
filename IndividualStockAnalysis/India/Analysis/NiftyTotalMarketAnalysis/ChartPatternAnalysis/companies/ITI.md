# ITI — ITI Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹276.80 is 5.2% above the last close ₹263.15.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, shakeout, upper half.

![weekly chart](../charts/ITI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹263.15 | ₹331.75 | ₹210.76 | 20.7% | ₹246.04 | ₹269.64 | 3,101,100 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-23 | ₹284.93 | |
| Cup low | 2026-11-30 | ₹253.15 | 11.2% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹276.80 | 2.9% below the left peak |
| Handle low | 2026-12-02 | ₹257.30 | 7.0% below the pivot |
| Last close | 2026-12-07 | ₹263.15 | -4.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.4% under the year's high ₹332.95 (2025-11-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.2% from ₹210.76 (2026-10-26) to ₹284.93 (2026-11-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 9.1%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 34.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.2% from the left peak ₹284.93 (2026-11-23) to the low ₹253.15 (2026-11-30) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.2% against the Nifty 500's 0.6% over the same weeks: 19.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹263.74) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.5 months, 2026-11-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹257.30 on 2026-12-02, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹257.30 against the base's midpoint ₹269.04 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹257.30 against the 10-week average ₹243.99 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.0% from the pivot ₹276.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹276.80 is 2.9% below the left peak ₹284.93 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-24 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, handle length, upper half, above 10wk |
| 2025-12-19 | 12.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-10 | 21.5% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, base length, upper half, above 10wk, handle drop |
| 2026-04-22 | 13.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-06-19 | 35.3% | Cup forming — right side not yet recovered: 19.2% below the left peak, 35.3% deep so far | no | clear uptrend, vs market, rounded |
| 2026-08-10 | 28.9% | Handle forming for 10 sessions; pivot ₹284.93 is 8.3% above the last close ₹263.15 | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
