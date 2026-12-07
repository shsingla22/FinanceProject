# TRIDENT — Trident Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 24 sessions; pivot ₹25.19 is 4.6% above the last close ₹24.09.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half, no wedge.

![weekly chart](../charts/TRIDENT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹24.09 | ₹30.94 | ₹20.15 | 22.1% | ₹22.86 | ₹23.98 | 10,644,179 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-03 | ₹27.34 | |
| Cup low | 2026-10-23 | ₹20.15 | 26.3% below the peak |
| Handle starts (the pivot) | 2026-11-03 | ₹25.19 | 7.9% below the left peak |
| Handle low | 2026-11-27 | ₹22.63 | 10.2% below the pivot |
| Last close | 2026-12-07 | ₹24.09 | -4.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹33.66 (2025-07-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.4% from ₹21.98 (2026-03-17) to ₹27.34 (2026-07-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.1%); ranges 16.9%, 2.7%, 3.2%, 6.2%, 4.6%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 42.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.3% from the left peak ₹27.34 (2026-07-03) to the low ₹20.15 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.3% against the Nifty 500's 10.0% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 19 weekly closes (26.3%) in its lower third (≤ ₹22.55) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.2 months, 2026-07-03 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹22.63 on 2026-11-27, -0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 114.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹22.63 against the base's midpoint ₹23.74 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹22.63 against the 10-week average ₹22.58 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.2% from the pivot ₹25.19 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹25.19 is 7.9% below the left peak ₹27.34 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-22 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, handle length, upper half, above 10wk |
| 2026-01-08 | 15.4% | Cup without a handle: the right side ran past the left peak ₹28.50 on 2026-02-03 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-02-03 | 29.0% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-07 | 13.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-11-03 | 10.2% | Right side at the high — handle not yet formed | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
