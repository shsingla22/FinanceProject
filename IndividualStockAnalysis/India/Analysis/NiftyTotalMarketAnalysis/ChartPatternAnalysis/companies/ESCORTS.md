# ESCORTS — Escorts Kubota Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/ESCORTS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,554.30 | ₹3,987.80 | ₹2,361.00 | 35.9% | ₹2,575.75 | ₹2,806.09 | 140,157 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-04 | ₹3,173.10 | |
| Cup low | 2026-10-01 | ₹2,550.10 | 19.6% below the peak |
| Handle starts (the pivot) | 2026-10-05 | ₹2,888.40 | 9.0% below the left peak |
| Handle low | 2026-11-02 | ₹2,411.60 | 16.5% below the pivot |
| Last close | 2026-12-07 | ₹2,554.30 | -11.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.1% under the year's high ₹4,180.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.5% from ₹2,700.00 (2026-06-02) to ₹3,173.10 (2026-08-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 8.2%, 4.5%, 5.5%, 6.0%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 77.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 19.6% from the left peak ₹3,173.10 (2026-08-04) to the low ₹2,550.10 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 19.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.6% against the Nifty 500's 7.9% over the same weeks: 2.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 10 weekly closes (20.0%) in its lower third (≤ ₹2,757.77) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.0 months, 2026-08-04 to 2026-11-02 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-10-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,411.60 on 2026-11-02, 9.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,411.60 against the base's midpoint ₹2,861.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,411.60 against the 10-week average ₹2,729.78 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 16.5% from the pivot ₹2,888.40 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,888.40 is 9.0% below the left peak ₹3,173.10 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-06 | 18.0% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-10 | 12.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-07 | 20.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
