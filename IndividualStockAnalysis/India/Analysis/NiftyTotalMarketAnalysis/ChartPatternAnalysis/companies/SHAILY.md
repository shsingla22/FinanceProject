# SHAILY — Shaily Engineering Plastics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk.

![weekly chart](../charts/SHAILY.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,420.10 | ₹3,615.20 | ₹1,770.90 | 5.4% | ₹3,184.69 | ₹3,088.61 | 164,679 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-30 | ₹3,245.00 | |
| Cup low | 2026-11-06 | ₹2,890.10 | 10.9% below the peak |
| Handle starts (the pivot) | 2026-11-20 | ₹3,199.70 | 1.4% below the left peak |
| Handle low | 2026-11-25 | ₹2,841.00 | 11.2% below the pivot |
| Last close | 2026-12-07 | ₹3,420.10 | +6.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.2% under the year's high ₹3,615.20 (2026-08-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 83.2% from ₹1,770.90 (2026-04-15) to ₹3,245.00 (2026-10-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 10.0%, 4.3%, 5.1%, 18.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 133.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.9% from the left peak ₹3,245.00 (2026-10-30) to the low ₹2,890.10 (2026-11-06) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% while the Nifty 500 did not fall at all over the same weeks | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹3,008.40) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-10-30 to 2026-11-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-11-20 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹2,841.00 on 2026-11-25, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,841.00 against the base's midpoint ₹3,067.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,841.00 against the 10-week average ₹3,069.05 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.2% from the pivot ₹3,199.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,199.70 is 1.4% below the left peak ₹3,245.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-11 | 15.6% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-03-20 | 12.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half |
| 2026-06-10 | 18.6% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-08-11 | 13.0% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-09-09 | 12.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
