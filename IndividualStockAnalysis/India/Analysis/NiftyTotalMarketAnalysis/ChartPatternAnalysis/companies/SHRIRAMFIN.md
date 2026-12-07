# SHRIRAMFIN — Shriram Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,024.80 is 13.9% above the last close ₹899.95.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/SHRIRAMFIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹899.95 | ₹1,153.70 | ₹810.10 | 22.0% | ₹919.80 | ₹988.84 | 6,527,907 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-06 | ₹1,153.70 | |
| Cup low | 2026-10-28 | ₹810.10 | 29.8% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹1,024.80 | 11.2% below the left peak |
| Handle low | 2026-12-04 | ₹888.10 | 13.3% below the pivot |
| Last close | 2026-12-07 | ₹899.95 | -12.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 103.7% from ₹566.50 (2025-08-29) to ₹1,153.70 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 11.5%, 7.2%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 81.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-10-30, 2026-11-27, 2026-12-04) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.8% from the left peak ₹1,153.70 (2026-08-06) to the low ₹810.10 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.8% against the Nifty 500's 9.8% over the same weeks: 3.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 17 weekly closes (17.6%) in its lower third (≤ ₹924.63) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-06 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹888.10 on 2026-12-04, 3.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 131.1% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹888.10 against the base's midpoint ₹981.90 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹888.10 against the 10-week average ₹924.31 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.3% from the pivot ₹1,024.80 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,024.80 is 11.2% below the left peak ₹1,153.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-26 | 10.9% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, handle length, upper half, above 10wk |
| 2026-04-21 | 13.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-11-25 | 13.3% | Cup forming — right side not yet recovered: 12.2% below the left peak, 13.3% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
