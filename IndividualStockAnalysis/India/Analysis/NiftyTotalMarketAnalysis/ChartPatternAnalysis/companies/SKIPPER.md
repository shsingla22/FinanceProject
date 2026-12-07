# SKIPPER — Skipper Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, rounded, base length, handle length.

![weekly chart](../charts/SKIPPER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹514.80 | ₹616.80 | ₹327.05 | 16.5% | ₹508.70 | ₹531.18 | 568,871 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-05 | ₹546.75 | |
| Cup low | 2026-11-25 | ₹473.65 | 13.4% below the peak |
| Handle starts (the pivot) | 2026-12-03 | ₹537.50 | 1.7% below the left peak |
| Handle low | 2026-12-07 | ₹513.15 | 4.5% below the pivot |
| Last close | 2026-12-07 | ₹514.80 | -4.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.4% under the year's high ₹616.80 (2026-09-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.2% from ₹327.05 (2026-03-09) to ₹546.75 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 7.9%, 7.8%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 83.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.4% from the left peak ₹546.75 (2026-11-05) to the low ₹473.65 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.4% against the Nifty 500's 1.4% over the same weeks: 9.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹498.02) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.1 months, 2026-11-05 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-12-03 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹513.15 on 2026-12-07, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 44.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹513.15 against the base's midpoint ₹510.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹513.15 against the 10-week average ₹508.70 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.5% from the pivot ₹537.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹537.50 is 1.7% below the left peak ₹546.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-02 | 29.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-10 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-29 | 17.1% | Cup without a handle: the right side ran past the left peak ₹523.90 on 2026-05-29 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-06-04 | 11.0% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-07-06 | 11.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-09-07 | 16.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
