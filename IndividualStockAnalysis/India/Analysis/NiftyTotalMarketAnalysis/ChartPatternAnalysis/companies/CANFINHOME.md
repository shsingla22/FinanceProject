# CANFINHOME — Can Fin Homes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹808.85 is 3.1% above the last close ₹784.70.** Does not qualify — fails clear uptrend, prior uptrend, shakeout, upper half.

![weekly chart](../charts/CANFINHOME.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹784.70 | ₹971.50 | ₹693.00 | 19.2% | ₹754.87 | ₹804.21 | 270,143 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-21 | ₹852.35 | |
| Cup low | 2026-10-23 | ₹693.00 | 18.7% below the peak |
| Handle starts (the pivot) | 2026-11-23 | ₹808.85 | 5.1% below the left peak |
| Handle low | 2026-11-25 | ₹766.30 | 5.3% below the pivot |
| Last close | 2026-12-07 | ₹784.70 | -3.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹971.50 (2025-12-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.3% from ₹708.60 (2025-08-29) to ₹852.35 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.9%, 6.8%, 3.5%, 5.4%, 3.5%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 36.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.7% from the left peak ₹852.35 (2026-08-21) to the low ₹693.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 9.2% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹746.12) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.5 months, 2026-08-21 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹766.30 on 2026-11-25, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹766.30 against the base's midpoint ₹772.67 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹766.30 against the 10-week average ₹742.77 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.3% from the pivot ₹808.85 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹808.85 is 5.1% below the left peak ₹852.35 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-26 | 10.0% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-27 | 16.0% | Breakout on 2026-07-03 over the pivot ₹898.75 on volume +180.2% vs normal; last close ₹784.70, -12.7% from the pivot — since fallen below the handle's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-07-13 | 26.3% | Cup forming — right side not yet recovered: 16.6% below the left peak, 26.3% deep so far | no | vs market, rounded |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
