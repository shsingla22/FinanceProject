# RELIGARE — Religare Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 21 sessions; pivot ₹238.25 is 9.4% above the last close ₹217.86.** Does not qualify — fails vs market, upper half, above 10wk.

![weekly chart](../charts/RELIGARE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹217.86 | ₹280.00 | ₹196.51 | 22.2% | ₹222.23 | ₹238.74 | 1,119,678 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-10 | ₹261.59 | |
| Cup low | 2026-10-23 | ₹201.91 | 22.8% below the peak |
| Handle starts (the pivot) | 2026-11-06 | ₹238.25 | 8.9% below the left peak |
| Handle low | 2026-11-18 | ₹215.00 | 9.8% below the pivot |
| Last close | 2026-12-07 | ₹217.86 | -8.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.6% under the year's high ₹280.00 (2026-06-25); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 33.1% from ₹196.51 (2026-03-09) to ₹261.59 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 12.3%, 6.9%, 8.3%, 4.4%, 5.4%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 59.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.8% from the left peak ₹261.59 (2026-09-10) to the low ₹201.91 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.8% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 9 weekly closes (44.4%) in its lower third (≤ ₹221.80) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.9 months, 2026-09-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹215.00 on 2026-11-18, 4.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 8.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹215.00 against the base's midpoint ₹231.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹215.00 against the 10-week average ₹226.87 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.8% from the pivot ₹238.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹238.25 is 8.9% below the left peak ₹261.59 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-28 | 19.6% | Breakout on 2026-01-05 over the pivot ₹251.00 on volume +255.6% vs normal; last close ₹217.86, -13.2% from the pivot — since fallen below the handle's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| 2026-01-07 | 17.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-11 | 26.9% | Breakout on 2026-05-22 over the pivot ₹237.00 on volume +1.4% vs normal; last close ₹217.86, -8.1% from the pivot | no | vs market, upper half, above 10wk, no wedge, breakout volume |
| 2026-04-29 | 10.1% | Cup without a handle: the right side ran past the left peak ₹237.00 on 2026-05-25 without a pullback of a week | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |
| 2026-06-25 | 20.3% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
