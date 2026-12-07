# RAILTEL — Railtel Corporation Of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹267.13 is 10.6% above the last close ₹241.43.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/RAILTEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹241.43 | ₹391.00 | ₹220.06 | 38.2% | ₹243.09 | ₹275.37 | 883,202 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-30 | ₹281.00 | |
| Cup low | 2026-11-02 | ₹220.06 | 21.7% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹267.13 | 4.9% below the left peak |
| Handle low | 2026-12-04 | ₹236.24 | 11.6% below the pivot |
| Last close | 2026-12-07 | ₹241.43 | -9.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.9% under the year's high ₹400.80 (2025-10-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.7% from ₹245.00 (2026-03-30) to ₹281.00 (2026-09-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 10.9%, 5.6%, 5.1%, 9.2%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.7% from the left peak ₹281.00 (2026-09-30) to the low ₹220.06 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.7% against the Nifty 500's 3.8% over the same weeks: 5.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹240.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹236.24 on 2026-12-04, 4.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹236.24 against the base's midpoint ₹250.53 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹236.24 against the 10-week average ₹244.66 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.6% from the pivot ₹267.13 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹267.13 is 4.9% below the left peak ₹281.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-26 | 17.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-16 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half |
| 2026-06-18 | 33.2% | Cup forming — right side not yet recovered: 26.7% below the left peak, 33.2% deep so far | no | clear uptrend, vs market, rounded |
| 2026-08-19 | 16.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| 2026-11-11 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
