# NHPC — NHPC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹80.35 is 1.7% above the last close ₹78.99.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half.

![weekly chart](../charts/NHPC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹78.99 | ₹86.83 | ₹68.79 | 9.0% | ₹75.85 | ₹76.65 | 12,267,705 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-05 | ₹83.53 | |
| Cup low | 2026-11-18 | ₹73.56 | 11.9% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹80.35 | 3.8% below the left peak |
| Handle low | 2026-12-02 | ₹77.26 | 3.8% below the pivot |
| Last close | 2026-12-07 | ₹78.99 | -1.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.2% under the year's high ₹87.23 (2025-10-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.4% from ₹68.79 (2026-10-26) to ₹83.53 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 5.8%, 1.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 41.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.9% from the left peak ₹83.53 (2026-11-05) to the low ₹73.56 (2026-11-18) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.9% against the Nifty 500's 1.0% over the same weeks: 12.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹76.88) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-05 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹77.26 on 2026-12-02, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹77.26 against the base's midpoint ₹78.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹77.26 against the 10-week average ₹75.10 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.8% from the pivot ₹80.35 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹80.35 is 3.8% below the left peak ₹83.53 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-19 | 16.6% | Base failed — the handle broke the cup's low | no | prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-01-05 | 12.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk |
| 2026-04-29 | 12.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-07-21 | 17.1% | Handle forming for 22 sessions; pivot ₹83.53 is 5.7% above the last close ₹78.99 | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| 2026-09-09 | 11.7% | Cup without a handle: the right side ran past the left peak ₹77.89 on 2026-11-05 without a pullback of a week | no | clear uptrend, prior uptrend, depth, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
