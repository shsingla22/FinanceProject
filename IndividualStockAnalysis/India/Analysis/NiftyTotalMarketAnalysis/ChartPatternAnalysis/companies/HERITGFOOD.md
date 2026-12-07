# HERITGFOOD — Heritage Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 14 sessions; pivot ₹394.20 is 5.5% above the last close ₹373.50.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/HERITGFOOD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹373.50 | ₹485.00 | ₹292.55 | 23.0% | ₹374.86 | ₹362.39 | 226,105 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-15 | ₹429.25 | |
| Cup low | 2026-10-26 | ₹332.55 | 22.5% below the peak |
| Handle starts (the pivot) | 2026-11-17 | ₹394.20 | 8.2% below the left peak |
| Handle low | 2026-12-04 | ₹363.05 | 7.9% below the pivot |
| Last close | 2026-12-07 | ₹373.50 | -5.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.8% under the year's high ₹503.80 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.7% from ₹292.55 (2026-03-30) to ₹429.25 (2026-10-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 9.5%, 4.6%, 5.6%, 5.5%, 4.1%, 4.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 56.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.5% from the left peak ₹429.25 (2026-10-15) to the low ₹332.55 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 3.8% over the same weeks: 6.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹364.78) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹363.05 on 2026-12-04, 2.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 15.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹363.05 against the base's midpoint ₹380.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹363.05 against the 10-week average ₹377.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.9% from the pivot ₹394.20 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹394.20 is 8.2% below the left peak ₹429.25 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-11 | 18.3% | Breakout on 2026-08-06 over the pivot ₹352.50 on volume +352.2% vs normal; last close ₹373.50, +6.0% from the pivot | no | clear uptrend, vs market, upper half, above 10wk |
| 2026-06-25 | 10.1% | Breakout on 2026-08-06 over the pivot ₹346.30 on volume +352.2% vs normal; last close ₹373.50, +7.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-21 | 11.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
