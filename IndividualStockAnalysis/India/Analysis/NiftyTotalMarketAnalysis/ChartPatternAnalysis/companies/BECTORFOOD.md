# BECTORFOOD — Mrs. Bectors Food Specialities Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk.

![weekly chart](../charts/BECTORFOOD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹234.74 | ₹279.90 | ₹165.00 | 16.1% | ₹211.75 | ₹207.09 | 1,109,703 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-19 | ₹265.80 | |
| Cup low | 2026-09-02 | ₹222.14 | 16.4% below the peak |
| Handle starts (the pivot) | 2026-09-10 | ₹247.71 | 6.8% below the left peak |
| Handle low | 2026-09-15 | ₹221.50 | 10.6% below the pivot |
| Last close | 2026-12-07 | ₹234.74 | -5.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.8% under the year's high ₹301.24 (2025-08-12) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.1% from ₹165.00 (2026-07-15) to ₹265.80 (2026-08-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 10.0%, 11.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 77.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.4% from the left peak ₹265.80 (2026-08-19) to the low ₹222.14 (2026-09-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.4% against the Nifty 500's 1.6% over the same weeks: 10.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹236.69) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-08-19 to 2026-09-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-09-10 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹221.50 on 2026-09-15, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 12.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹221.50 against the base's midpoint ₹243.97 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹221.50 against the 10-week average ₹224.61 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.6% from the pivot ₹247.71 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹247.71 is 6.8% below the left peak ₹265.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-27 | 11.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2025-12-12 | 25.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-02-03 | 36.0% | Cup without a handle: the right side ran past the left peak ₹257.62 on 2026-08-19 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-04-22 | 21.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| 2026-06-22 | 13.9% | Cup without a handle: the right side ran past the left peak ₹191.69 on 2026-07-17 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
