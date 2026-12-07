# INDUSINDBK — IndusInd Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹1,004.60 is 7.8% above the last close ₹932.00.** Does not qualify — fails rounded, upper half, above 10wk.

![weekly chart](../charts/INDUSINDBK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹932.00 | ₹1,077.85 | ₹750.50 | 13.5% | ₹904.18 | ₹945.84 | 3,560,640 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-22 | ₹1,077.85 | |
| Cup low | 2026-11-02 | ₹827.50 | 23.2% below the peak |
| Handle starts (the pivot) | 2026-11-23 | ₹1,004.60 | 6.8% below the left peak |
| Handle low | 2026-12-04 | ₹895.40 | 10.9% below the pivot |
| Last close | 2026-12-07 | ₹932.00 | -7.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.7% from ₹710.60 (2025-09-26) to ₹1,077.85 (2026-07-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 9.8%, 5.1%, 8.0%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 70.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.2% from the left peak ₹1,077.85 (2026-07-22) to the low ₹827.50 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.2% against the Nifty 500's 10.0% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 18 weekly closes (33.3%) in its lower third (≤ ₹910.95) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.5 months, 2026-07-22 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹895.40 on 2026-12-04, 6.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹895.40 against the base's midpoint ₹952.67 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹895.40 against the 10-week average ₹899.66 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.9% from the pivot ₹1,004.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,004.60 is 6.8% below the left peak ₹1,077.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-02-07 | 44.2% | Breakout on 2026-02-26 over the pivot ₹961.90 on volume +127.9% vs normal; last close ₹932.00, -3.1% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, above 10wk, no wedge |
| 2026-01-19 | 11.5% | Breakout on 2026-02-26 over the pivot ₹959.60 on volume +127.9% vs normal; last close ₹932.00, -2.9% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, no wedge |
| 2026-02-26 | 22.5% | Breakout on 2026-07-03 over the pivot ₹957.90 on volume +60.0% vs normal; last close ₹932.00, -2.7% from the pivot | no | handle length, no wedge |
| 2026-11-23 | 10.9% | Cup forming — right side not yet recovered: 7.2% below the left peak, 10.9% deep so far | no | depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
