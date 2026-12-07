# BHARTIHEXA — Bharti Hexacom Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/BHARTIHEXA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,545.80 | ₹1,850.50 | ₹1,359.20 | 16.5% | ₹1,604.64 | ₹1,554.52 | 235,319 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-03 | ₹1,759.00 | |
| Cup low | 2026-11-12 | ₹1,579.80 | 10.2% below the peak |
| Handle starts (the pivot) | 2026-11-16 | ₹1,725.40 | 1.9% below the left peak |
| Handle low | 2026-11-25 | ₹1,571.40 | 8.9% below the pivot |
| Last close | 2026-12-07 | ₹1,545.80 | -10.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.1% under the year's high ₹1,955.60 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.4% from ₹1,359.20 (2026-10-06) to ₹1,759.00 (2026-11-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 7.7%, 7.3%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 73.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.2% from the left peak ₹1,759.00 (2026-11-03) to the low ₹1,579.80 (2026-11-12) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.2% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹1,639.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-03 to 2026-11-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,571.40 on 2026-11-25, 4.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 68.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,571.40 against the base's midpoint ₹1,669.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,571.40 against the 10-week average ₹1,587.29 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.9% from the pivot ₹1,725.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,725.40 is 1.9% below the left peak ₹1,759.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-29 | 17.7% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-09 | 16.8% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, base length, upper half, above 10wk |
| 2026-05-20 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-07-30 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
