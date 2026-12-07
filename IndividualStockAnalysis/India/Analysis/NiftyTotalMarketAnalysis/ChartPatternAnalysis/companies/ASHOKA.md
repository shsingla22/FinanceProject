# ASHOKA — Ashoka Buildcon Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹119.50 is 11.4% above the last close ₹107.30.** Does not qualify — fails clear uptrend, prior uptrend, vs market, upper half.

![weekly chart](../charts/ASHOKA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹107.30 | ₹178.51 | ₹95.31 | 39.9% | ₹105.58 | ₹115.39 | 3,243,323 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-31 | ₹129.00 | |
| Cup low | 2026-10-29 | ₹95.31 | 26.1% below the peak |
| Handle starts (the pivot) | 2026-11-23 | ₹119.50 | 7.4% below the left peak |
| Handle low | 2026-12-04 | ₹106.00 | 11.3% below the pivot |
| Last close | 2026-12-07 | ₹107.30 | -10.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 39.9% under the year's high ₹214.50 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.7% from ₹101.00 (2026-03-30) to ₹129.00 (2026-08-31) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 14.0%, 11.3%, 6.2%, 10.2%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 11.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-27); 1 such down week(s) (2026-11-20) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.1% from the left peak ₹129.00 (2026-08-31) to the low ₹95.31 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.1% against the Nifty 500's 8.6% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 11 weekly closes (54.5%) in its lower third (≤ ₹106.54) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹106.00 on 2026-12-04, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 25.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹106.00 against the base's midpoint ₹112.16 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹106.00 against the 10-week average ₹105.38 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.3% from the pivot ₹119.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹119.50 is 7.4% below the left peak ₹129.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-23 | 21.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-05-07 | 18.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-06-15 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-23 | 11.3% | Cup forming — right side not yet recovered: 10.2% below the left peak, 11.3% deep so far | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
