# KAYNES — Kaynes Technology India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/KAYNES.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,723.00 | ₹5,529.00 | ₹2,672.40 | 50.7% | ₹3,066.19 | ₹3,329.55 | 1,272,124 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-27 | ₹3,557.00 | |
| Cup low | 2026-10-28 | ₹3,112.00 | 12.5% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹3,499.00 | 1.6% below the left peak |
| Handle low | 2026-11-16 | ₹2,744.00 | 21.6% below the pivot |
| Last close | 2026-12-07 | ₹2,723.00 | -22.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.9% under the year's high ₹7,105.00 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.8% from ₹2,995.00 (2026-05-20) to ₹3,557.00 (2026-10-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 7.7%, 7.6%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 62.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.5% from the left peak ₹3,557.00 (2026-10-27) to the low ₹3,112.00 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.5% against the Nifty 500's 0.0% over the same weeks: 365.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹3,260.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-10-27 to 2026-11-16 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-11-12 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹2,744.00 on 2026-11-16, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 62.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,744.00 against the base's midpoint ₹3,334.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,744.00 against the 10-week average ₹3,310.09 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 21.6% from the pivot ₹3,499.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,499.00 is 1.6% below the left peak ₹3,557.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-11 | 10.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-05-08 | 34.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-08-26 | 20.0% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
