# PETRONET — Petronet LNG Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/PETRONET.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹336.90 | ₹345.00 | ₹235.35 | 2.4% | ₹313.23 | ₹292.10 | 3,329,337 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-27 | ₹326.40 | |
| Cup low | 2026-03-04 | ₹271.75 | 16.7% below the peak |
| Handle starts (the pivot) | 2026-03-12 | ₹301.95 | 7.5% below the left peak |
| Handle low | 2026-03-19 | ₹269.10 | 10.9% below the pivot |
| Last close | 2026-12-07 | ₹336.90 | +11.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.0% under the year's high ₹326.50 (2025-05-15); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹263.50 (2025-12-16) to ₹326.40 (2026-02-27) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 9.8%, 15.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 98.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-03-06, 2026-03-13) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.7% from the left peak ₹326.40 (2026-02-27) to the low ₹271.75 (2026-03-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.7% against the Nifty 500's 3.3% over the same weeks: 5.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹289.97) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.7 months, 2026-02-27 to 2026-03-19 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-03-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹269.10 on 2026-03-19, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 50.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹269.10 against the base's midpoint ₹299.07 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹269.10 against the 10-week average ₹290.78 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.9% from the pivot ₹301.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹301.95 is 7.5% below the left peak ₹326.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
