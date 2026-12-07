# RECLTD — REC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹316.65 is 7.0% above the last close ₹296.00.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/RECLTD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹296.00 | ₹387.80 | ₹281.90 | 23.7% | ₹297.10 | ₹325.13 | 5,976,710 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-14 | ₹314.95 | |
| Cup low | 2026-11-04 | ₹281.90 | 10.5% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹316.65 | -0.5% below the left peak |
| Handle low | 2026-11-18 | ₹289.90 | 8.4% below the pivot |
| Last close | 2026-12-07 | ₹296.00 | -6.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.9% under the year's high ₹388.30 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.0% from ₹286.20 (2026-10-01) to ₹314.95 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 6.4%, 6.8%, 4.6%, 3.0%, 4.9%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 90.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.5% from the left peak ₹314.95 (2026-10-14) to the low ₹281.90 (2026-11-04) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.5% against the Nifty 500's 3.8% over the same weeks: 2.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹292.92) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹289.90 on 2026-11-18, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 39.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹289.90 against the base's midpoint ₹298.42 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹289.90 against the 10-week average ₹298.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.4% from the pivot ₹316.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹316.65 is -0.5% ABOVE the left peak ₹314.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-18 | 15.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-01-06 | 12.4% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk |
| 2026-04-21 | 17.2% | Breakout on 2026-07-29 over the pivot ₹372.35 on volume +20.7% vs normal; last close ₹296.00, -20.5% from the pivot — since fallen below the handle's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, no wedge, breakout volume |
| 2026-07-29 | 25.6% | Cup forming — right side not yet recovered: 21.8% below the left peak, 25.6% deep so far | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
