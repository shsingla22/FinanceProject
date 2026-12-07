# ASKAUTOLTD — ASK Automotive Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹656.05 is 6.1% above the last close ₹618.50.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/ASKAUTOLTD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹618.50 | ₹687.70 | ₹375.30 | 10.1% | ₹604.33 | ₹563.34 | 227,584 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-23 | ₹678.75 | |
| Cup low | 2026-10-23 | ₹527.80 | 22.2% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹656.05 | 3.3% below the left peak |
| Handle low | 2026-12-04 | ₹599.00 | 8.7% below the pivot |
| Last close | 2026-12-07 | ₹618.50 | -5.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.3% under the year's high ₹687.70 (2026-08-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 80.9% from ₹375.30 (2026-03-09) to ₹678.75 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 12.8%, 6.9%, 6.7%, 5.6%, 8.5%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 38.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.2% from the left peak ₹678.75 (2026-09-23) to the low ₹527.80 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.2% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹578.12) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹599.00 on 2026-12-04, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 34.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹599.00 against the base's midpoint ₹603.27 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹599.00 against the 10-week average ₹604.30 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.7% from the pivot ₹656.05 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹656.05 is 3.3% below the left peak ₹678.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-24 | 35.1% | Cup without a handle: the right side ran past the left peak ₹578.50 on 2026-08-05 without a pullback of a week | no | vs market, rounded, base length |
| 2025-11-28 | 10.9% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2025-12-24 | 19.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-06 | 10.1% | Breakout on 2026-07-09 over the pivot ₹479.80 on volume +176.4% vs normal; last close ₹618.50, +28.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-08-06 | 12.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
