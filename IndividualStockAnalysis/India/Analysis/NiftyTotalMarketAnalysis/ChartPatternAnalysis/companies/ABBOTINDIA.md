# ABBOTINDIA — Abbott India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length.

![weekly chart](../charts/ABBOTINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹27,575.00 | ₹30,200.00 | ₹24,650.00 | 8.7% | ₹26,496.50 | ₹26,688.83 | 8,963 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-29 | ₹27,850.00 | |
| Cup low | 2026-10-23 | ₹24,650.00 | 11.5% below the peak |
| Handle starts (the pivot) | 2026-12-03 | ₹28,620.00 | -2.8% below the left peak |
| Handle low | 2026-12-07 | ₹27,540.00 | 3.8% below the pivot |
| Last close | 2026-12-07 | ₹27,575.00 | -3.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 9.2% under the year's high ₹30,670.00 (2025-09-22); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.8% from ₹25,135.00 (2026-09-11) to ₹27,850.00 (2026-09-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 6.8%, 3.8%, 4.8%, 6.6%, 5.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.5% from the left peak ₹27,850.00 (2026-09-29) to the low ₹24,650.00 (2026-10-23) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 3.8% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹25,716.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-09-29 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-12-03 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹27,540.00 on 2026-12-07, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 74.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹27,540.00 against the base's midpoint ₹26,250.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹27,540.00 against the 10-week average ₹26,496.50 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.8% from the pivot ₹28,620.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹28,620.00 is -2.8% ABOVE the left peak ₹27,850.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-25 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| 2025-12-31 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk |
| 2026-03-05 | 11.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, upper half, above 10wk |
| 2026-05-18 | 10.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, handle length, upper half, above 10wk, handle drop |
| 2026-07-22 | 13.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
