# AARTIDRUGS — Aarti Drugs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹527.50 is 3.0% above the last close ₹511.95.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/AARTIDRUGS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹511.95 | ₹527.50 | ₹318.95 | 2.9% | ₹455.51 | ₹421.96 | 1,172,036 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-10 | ₹534.00 | |
| Cup low | 2026-03-30 | ₹318.95 | 40.3% below the peak |
| Handle starts (the pivot) | 2026-11-13 | ₹527.50 | 1.2% below the left peak |
| Handle low | 2026-11-25 | ₹475.50 | 9.9% below the pivot |
| Last close | 2026-12-07 | ₹511.95 | -2.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.3% under the year's high ₹564.05 (2025-07-21); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 71.2% from ₹312.00 (2025-04-07) to ₹534.00 (2025-11-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 13.7%, 15.9%, 7.1%, 5.0%, 7.0%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 23.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 6 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-10-30, 2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 40.3% from the left peak ₹534.00 (2025-11-10) to the low ₹318.95 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 40.3% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 40.3% against the Nifty 500's 14.8% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 28 of the cup's 52 weekly closes (53.8%) in its lower third (≤ ₹390.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 12.9 months, 2025-11-10 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹475.50 on 2026-11-25, 4.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹475.50 against the base's midpoint ₹426.48 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹475.50 against the 10-week average ₹439.78 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.9% from the pivot ₹527.50 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹527.50 is 1.2% below the left peak ₹534.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-24 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-03 | 24.5% | Cup without a handle: the right side ran past the left peak ₹422.20 on 2026-07-16 without a pullback of a week | no | clear uptrend, rounded |
| 2026-05-26 | 10.4% | Cup without a handle: the right side ran past the left peak ₹407.20 on 2026-07-15 without a pullback of a week | no | clear uptrend, prior uptrend, depth, vs market, base length |
| 2026-08-11 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-09-24 | 18.1% | Cup without a handle: the right side ran past the left peak ₹450.20 on 2026-11-03 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
