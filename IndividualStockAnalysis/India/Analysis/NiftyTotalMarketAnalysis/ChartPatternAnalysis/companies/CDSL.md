# CDSL — Central Depository Services (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹1,511.00 is 6.7% above the last close ₹1,416.00.** Does not qualify — fails clear uptrend, rounded, base length, upper half.

![weekly chart](../charts/CDSL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,416.00 | ₹1,638.90 | ₹1,116.30 | 13.6% | ₹1,352.19 | ₹1,338.37 | 1,454,071 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-20 | ₹1,673.70 | |
| Cup low | 2026-03-30 | ₹1,116.30 | 33.3% below the peak |
| Handle starts (the pivot) | 2026-11-30 | ₹1,511.00 | 9.7% below the left peak |
| Handle low | 2026-12-04 | ₹1,393.00 | 7.8% below the pivot |
| Last close | 2026-12-07 | ₹1,416.00 | -6.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹1,989.80 (2024-12-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.8% from ₹1,047.45 (2025-03-17) to ₹1,673.70 (2025-11-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 10.2%, 5.5%, 5.8%, 8.2%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 39.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-07-10, 2026-11-08, 2026-11-13); 1 such down week(s) (2026-05-08) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.3% from the left peak ₹1,673.70 (2025-11-20) to the low ₹1,116.30 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.3% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.3% against the Nifty 500's 14.8% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 19 of the cup's 52 weekly closes (36.5%) in its lower third (≤ ₹1,302.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 12.5 months, 2025-11-20 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,393.00 on 2026-12-04, 2.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 95.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,393.00 against the base's midpoint ₹1,395.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,393.00 against the 10-week average ₹1,334.84 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹1,511.00 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,511.00 is 9.7% below the left peak ₹1,673.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-20 | 17.7% | Breakout on 2026-07-10 over the pivot ₹1,396.80 on volume +364.4% vs normal; last close ₹1,416.00, +1.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout |
| 2026-07-13 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-08-27 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
