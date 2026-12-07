# AHLUCONT — Ahluwalia Contracts (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹549.75 is 8.8% above the last close ₹505.25.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/AHLUCONT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹505.25 | ₹1,025.00 | ₹496.30 | 50.7% | ₹530.89 | ₹676.10 | 148,317 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-16 | ₹574.45 | |
| Cup low | 2026-11-26 | ₹496.30 | 13.6% below the peak |
| Handle starts (the pivot) | 2026-11-30 | ₹549.75 | 4.3% below the left peak |
| Handle low | 2026-12-04 | ₹499.10 | 9.2% below the pivot |
| Last close | 2026-12-07 | ₹505.25 | -8.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 46.7% under the year's high ₹1,077.95 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.9% from ₹500.10 (2026-11-09) to ₹574.45 (2026-11-16) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 9.8%, 10.1%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 105.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.6% from the left peak ₹574.45 (2026-11-16) to the low ₹496.30 (2026-11-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.6% against the Nifty 500's 1.4% over the same weeks: 9.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹522.35) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹499.10 on 2026-12-04, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹499.10 against the base's midpoint ₹535.38 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹499.10 against the 10-week average ₹535.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.2% from the pivot ₹549.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹549.75 is 4.3% below the left peak ₹574.45 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-17 | 14.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-02-12 | 30.6% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, rounded, handle length, upper half, above 10wk, no wedge, handle drop |
| 2026-05-04 | 15.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk |
| 2026-07-16 | 10.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-10-14 | 13.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
