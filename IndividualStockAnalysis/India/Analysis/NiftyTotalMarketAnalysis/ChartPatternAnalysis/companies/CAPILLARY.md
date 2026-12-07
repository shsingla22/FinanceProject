# CAPILLARY — Capillary Technologies India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 42 sessions; pivot ₹609.95 is 20.6% above the last close ₹505.95.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/CAPILLARY.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹505.95 | ₹742.00 | ₹438.15 | 31.8% | ₹523.69 | ₹515.27 | 270,928 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-05 | ₹597.40 | |
| Cup low | 2026-09-09 | ₹438.15 | 26.7% below the peak |
| Handle starts (the pivot) | 2026-10-07 | ₹609.95 | -2.1% below the left peak |
| Handle low | 2026-11-02 | ₹484.50 | 20.6% below the pivot |
| Last close | 2026-12-07 | ₹505.95 | -17.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.2% under the year's high ₹798.95 (2025-11-26) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.7% from ₹464.25 (2026-03-27) to ₹597.40 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 14.0%, 3.9%, 8.4%, 5.3%, 3.5%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 32.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 26.7% from the left peak ₹597.40 (2026-08-05) to the low ₹438.15 (2026-09-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 26.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 3.3% over the same weeks: 8.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹491.23) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-05 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 42 sessions (8.4 weeks) from 2026-10-07 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹484.50 on 2026-11-02, 12.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 4.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹484.50 against the base's midpoint ₹517.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹484.50 against the 10-week average ₹527.86 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 20.6% from the pivot ₹609.95 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹609.95 is -2.1% ABOVE the left peak ₹597.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-07 | 20.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-06-12 | 10.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-10-07 | 14.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
