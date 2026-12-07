# UCOBANK — UCO Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹26.08 is 8.4% above the last close ₹24.05.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half.

![weekly chart](../charts/UCOBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹24.05 | ₹31.25 | ₹21.34 | 23.0% | ₹23.74 | ₹24.94 | 5,411,289 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-27 | ₹27.09 | |
| Cup low | 2026-10-26 | ₹21.34 | 21.2% below the peak |
| Handle starts (the pivot) | 2026-11-23 | ₹26.08 | 3.7% below the left peak |
| Handle low | 2026-12-07 | ₹23.95 | 8.2% below the pivot |
| Last close | 2026-12-07 | ₹24.05 | -7.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.8% under the year's high ₹34.20 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.9% from ₹22.22 (2026-03-30) to ₹27.09 (2026-07-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 5.9%, 5.5%, 7.9%, 3.8%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 79.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.2% from the left peak ₹27.09 (2026-07-27) to the low ₹21.34 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.2% against the Nifty 500's 10.0% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 16 weekly closes (25.0%) in its lower third (≤ ₹23.26) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2026-07-27 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹23.95 on 2026-12-07, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 76.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹23.95 against the base's midpoint ₹24.21 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹23.95 against the 10-week average ₹23.74 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.2% from the pivot ₹26.08 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹26.08 is 3.7% below the left peak ₹27.09 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-31 | 18.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-01-05 | 12.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, base length, upper half, above 10wk |
| 2026-02-25 | 26.6% | Breakout on 2026-05-07 over the pivot ₹27.16 on volume -17.4% vs normal; last close ₹24.05, -11.5% from the pivot — since fallen below the handle's low | no | clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, breakout volume |
| 2026-05-07 | 12.1% | Cup without a handle: the right side ran past the left peak ₹27.49 on 2026-06-17 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-06-17 | 29.0% | Cup forming — right side not yet recovered: 19.9% below the left peak, 29.0% deep so far | no | clear uptrend, vs market |
| 2026-10-15 | 14.0% | Cup without a handle: the right side ran past the left peak ₹24.80 on 2026-11-19 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
