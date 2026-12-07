# IEX — Indian Energy Exchange Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 12 sessions; pivot ₹119.00 is 8.8% above the last close ₹109.33.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, above 10wk.

![weekly chart](../charts/IEX.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹109.33 | ₹160.27 | ₹99.50 | 31.8% | ₹108.57 | ₹117.31 | 5,088,004 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-29 | ₹134.76 | |
| Cup low | 2026-10-26 | ₹99.50 | 26.2% below the peak |
| Handle starts (the pivot) | 2026-11-19 | ₹119.00 | 11.7% below the left peak |
| Handle low | 2026-12-03 | ₹107.90 | 9.3% below the pivot |
| Last close | 2026-12-07 | ₹109.33 | -8.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.3% under the year's high ₹205.00 (2025-07-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.6% from ₹114.60 (2026-03-30) to ₹134.76 (2026-07-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 5.7%, 5.8%, 5.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 2 such down week(s) (2026-11-20, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.2% from the left peak ₹134.76 (2026-07-29) to the low ₹99.50 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.2% against the Nifty 500's 10.0% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 17 weekly closes (35.3%) in its lower third (≤ ₹111.25) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-29 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹107.90 on 2026-12-03, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 62.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹107.90 against the base's midpoint ₹117.13 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹107.90 against the 10-week average ₹108.04 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.3% from the pivot ₹119.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹119.00 is 11.7% below the left peak ₹134.76 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-04 | 13.5% | Cup without a handle: the right side ran past the left peak ₹151.76 on 2026-01-09 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-01-09 | 37.9% | Cup forming — right side not yet recovered: 31.8% below the left peak, 37.9% deep so far | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-02-26 | 10.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-11 | 11.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
