# POLYMED — Poly Medicure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/POLYMED.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,640.20 | ₹1,952.30 | ₹1,182.00 | 16.0% | ₹1,582.01 | ₹1,626.27 | 90,201 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-12 | ₹1,913.70 | |
| Cup low | 2026-08-28 | ₹1,681.70 | 12.1% below the peak |
| Handle starts (the pivot) | 2026-09-02 | ₹1,858.00 | 2.9% below the left peak |
| Handle low | 2026-09-28 | ₹1,611.20 | 13.3% below the pivot |
| Last close | 2026-12-07 | ₹1,640.20 | -11.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.8% under the year's high ₹2,144.90 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.9% from ₹1,182.00 (2026-03-30) to ₹1,913.70 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 9.9%, 4.9%, 3.6%, 4.5%, 6.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 46.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-09-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.1% from the left peak ₹1,913.70 (2026-08-12) to the low ₹1,681.70 (2026-08-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.1% against the Nifty 500's 1.2% over the same weeks: 10.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 4 weekly closes (75.0%) in its lower third (≤ ₹1,759.03) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.5 months, 2026-08-12 to 2026-09-28 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-09-02 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,611.20 on 2026-09-28, 4.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 52.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,611.20 against the base's midpoint ₹1,797.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,611.20 against the 10-week average ₹1,716.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.3% from the pivot ₹1,858.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,858.00 is 2.9% below the left peak ₹1,913.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-12 | 16.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
