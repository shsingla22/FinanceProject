# AURIONPRO — Aurionpro Solution Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/AURIONPRO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹566.80 | ₹1,184.90 | ₹514.25 | 52.2% | ₹573.91 | ₹700.71 | 186,417 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-15 | ₹725.95 | |
| Cup low | 2026-10-01 | ₹593.35 | 18.3% below the peak |
| Handle starts (the pivot) | 2026-10-16 | ₹667.15 | 8.1% below the left peak |
| Handle low | 2026-10-19 | ₹582.60 | 12.7% below the pivot |
| Last close | 2026-12-07 | ₹566.80 | -15.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.6% under the year's high ₹1,309.90 (2025-09-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.5% from ₹663.00 (2026-09-09) to ₹725.95 (2026-09-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 11.2%, 18.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 72.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.3% from the left peak ₹725.95 (2026-09-15) to the low ₹593.35 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.3% against the Nifty 500's 4.7% over the same weeks: 3.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹637.55) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-09-15 to 2026-10-19 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 2 sessions (0.4 weeks) from 2026-10-16 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹582.60 on 2026-10-19, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 182.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹582.60 against the base's midpoint ₹659.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹582.60 against the 10-week average ₹656.45 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 12.7% from the pivot ₹667.15 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹667.15 is 8.1% below the left peak ₹725.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-23 | 13.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-16 | 11.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-06-23 | 13.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
