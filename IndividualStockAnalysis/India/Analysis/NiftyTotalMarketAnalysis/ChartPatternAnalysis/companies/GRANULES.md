# GRANULES — Granules India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹862.70 is 2.9% above the last close ₹838.20.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk, no wedge.

![weekly chart](../charts/GRANULES.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹838.20 | ₹923.65 | ₹531.80 | 9.2% | ₹819.88 | ₹828.17 | 1,280,764 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-30 | ₹859.70 | |
| Cup low | 2026-11-06 | ₹761.50 | 11.4% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹862.70 | -0.3% below the left peak |
| Handle low | 2026-11-30 | ₹805.00 | 6.7% below the pivot |
| Last close | 2026-12-07 | ₹838.20 | -2.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.9% under the year's high ₹923.65 (2026-09-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.3% from ₹529.85 (2025-11-25) to ₹859.70 (2026-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 10.9%, 9.7%, 5.3%, 6.2%, 4.7%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 122.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.4% from the left peak ₹859.70 (2026-10-30) to the low ₹761.50 (2026-11-06) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.4% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹794.23) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-10-30 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹805.00 on 2026-11-30, 1.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 38.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹805.00 against the base's midpoint ₹810.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹805.00 against the 10-week average ₹817.12 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.7% from the pivot ₹862.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹862.70 is -0.3% ABOVE the left peak ₹859.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 15.2% | Breakout on 2026-02-20 over the pivot ₹595.60 on volume +45.8% vs normal; last close ₹838.20, +40.7% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk |
| 2026-07-16 | 10.5% | Breakout on 2026-09-08 over the pivot ₹883.00 on volume +115.6% vs normal; last close ₹838.20, -5.1% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-15 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
