# AMBER — Amber Enterprises India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹7,006.00 is 2.5% above the last close ₹6,834.00.** Does not qualify — fails clear uptrend, vs market, upper half.

![weekly chart](../charts/AMBER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹6,834.00 | ₹8,974.00 | ₹5,400.50 | 23.8% | ₹6,520.20 | ₹7,124.07 | 294,461 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-28 | ₹7,794.00 | |
| Cup low | 2026-10-30 | ₹5,855.50 | 24.9% below the peak |
| Handle starts (the pivot) | 2026-11-26 | ₹7,006.00 | 10.1% below the left peak |
| Handle low | 2026-12-04 | ₹6,676.50 | 4.7% below the pivot |
| Last close | 2026-12-07 | ₹6,834.00 | -2.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.1% under the year's high ₹8,974.00 (2026-05-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.3% from ₹5,400.50 (2026-01-27) to ₹7,794.00 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 14.5%, 10.0%, 3.5%, 3.8%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 44.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.9% from the left peak ₹7,794.00 (2026-08-28) to the low ₹5,855.50 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 8.9% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹6,501.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.3 months, 2026-08-28 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹6,676.50 on 2026-12-04, 0.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹6,676.50 against the base's midpoint ₹6,824.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹6,676.50 against the 10-week average ₹6,486.80 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.7% from the pivot ₹7,006.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹7,006.00 is 10.1% below the left peak ₹7,794.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-29 | 37.4% | Cup without a handle: the right side ran past the left peak ₹8,626.00 on 2026-05-07 without a pullback of a week | no | vs market, rounded |
| 2026-02-27 | 24.8% | Cup without a handle: the right side ran past the left peak ₹8,142.50 on 2026-05-06 without a pullback of a week | no | clear uptrend, base length |
| 2026-05-07 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-06-19 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-07-16 | 14.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
