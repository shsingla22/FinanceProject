# FSL — Firstsource Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 26 sessions; pivot ₹319.00 is 7.4% above the last close ₹297.15.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk, handle drop.

![weekly chart](../charts/FSL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹297.15 | ₹358.00 | ₹202.00 | 17.0% | ₹287.27 | ₹270.58 | 2,278,999 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-05 | ₹341.90 | |
| Cup low | 2026-09-11 | ₹246.65 | 27.9% below the peak |
| Handle starts (the pivot) | 2026-10-30 | ₹319.00 | 6.7% below the left peak |
| Handle low | 2026-11-19 | ₹270.60 | 15.2% below the pivot |
| Last close | 2026-12-07 | ₹297.15 | -6.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.4% under the year's high ₹381.40 (2025-08-25) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.3% from ₹202.00 (2026-03-02) to ₹341.90 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 6.7%, 7.9%, 7.3%, 5.5%, 7.4%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 14.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-10-16); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.9% from the left peak ₹341.90 (2026-08-05) to the low ₹246.65 (2026-09-11) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.9% against the Nifty 500's 3.7% over the same weeks: 7.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 13 weekly closes (69.2%) in its lower third (≤ ₹278.40) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 26 sessions (5.2 weeks) from 2026-10-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹270.60 on 2026-11-19, 3.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹270.60 against the base's midpoint ₹294.27 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹270.60 against the 10-week average ₹277.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 15.2% from the pivot ₹319.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹319.00 is 6.7% below the left peak ₹341.90 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-19 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2025-12-22 | 14.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-25 | 19.4% | Breakout on 2026-07-29 over the pivot ₹274.01 on volume +2465.9% vs normal; last close ₹297.15, +8.4% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |
| 2026-09-15 | 15.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-10-30 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
