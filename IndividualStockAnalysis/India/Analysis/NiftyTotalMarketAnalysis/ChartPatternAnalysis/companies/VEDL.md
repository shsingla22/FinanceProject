# VEDL — Vedanta Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹248.88 is 1.2% above the last close ₹246.00.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart](../charts/VEDL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹246.00 | ₹360.00 | ₹187.98 | 31.7% | ₹246.24 | ₹270.48 | 11,041,211 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-08 | ₹265.41 | |
| Cup low | 2026-11-25 | ₹230.80 | 13.0% below the peak |
| Handle starts (the pivot) | 2026-11-30 | ₹248.88 | 6.2% below the left peak |
| Handle low | 2026-12-02 | ₹235.71 | 5.3% below the pivot |
| Last close | 2026-12-07 | ₹246.00 | -1.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.3% under the year's high ₹360.00 (2026-05-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.4% from ₹183.81 (2025-10-31) to ₹265.41 (2026-11-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 5.5%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 87.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.0% from the left peak ₹265.41 (2026-11-08) to the low ₹230.80 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.0% against the Nifty 500's 1.4% over the same weeks: 9.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹242.34) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.0 months, 2026-11-08 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹235.71 on 2026-12-02, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹235.71 against the base's midpoint ₹248.11 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹235.71 against the 10-week average ₹246.95 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.3% from the pivot ₹248.88 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹248.88 is 6.2% below the left peak ₹265.41 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-29 | 20.3% | Breakout on 2026-02-11 over the pivot ₹261.94 on volume -38.3% vs normal; last close ₹246.00, -6.1% from the pivot | no | vs market, rounded, base length, upper half, no wedge, breakout volume |
| 2026-03-11 | 14.7% | Cup without a handle: the right side ran past the left peak ₹278.22 on 2026-04-15 without a pullback of a week | no | rounded, base length |
| 2026-05-29 | 38.4% | Cup forming — right side not yet recovered: 31.7% below the left peak, 38.4% deep so far | no | vs market, base length |
| 2026-08-27 | 23.8% | Handle forming for 20 sessions; pivot ₹265.41 is 7.9% above the last close ₹246.00 | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
