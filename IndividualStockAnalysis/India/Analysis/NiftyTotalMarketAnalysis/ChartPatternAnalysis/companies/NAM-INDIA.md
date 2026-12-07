# NAM-INDIA — Nippon Life India Asset Management Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹1,131.40 is 15.7% above the last close ₹977.55.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/NAM-INDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹977.55 | ₹1,269.50 | ₹795.80 | 23.0% | ₹1,015.43 | ₹1,108.37 | 1,156,122 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-24 | ₹1,269.50 | |
| Cup low | 2026-10-23 | ₹881.60 | 30.6% below the peak |
| Handle starts (the pivot) | 2026-11-13 | ₹1,131.40 | 10.9% below the left peak |
| Handle low | 2026-12-02 | ₹950.10 | 16.0% below the pivot |
| Last close | 2026-12-07 | ₹977.55 | -13.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.7% from ₹780.25 (2025-08-29) to ₹1,269.50 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 7.2%, 9.2%, 4.7%, 11.4%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 99.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-11-20) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.6% from the left peak ₹1,269.50 (2026-08-24) to the low ₹881.60 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.6% against the Nifty 500's 9.2% over the same weeks: 3.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 12 weekly closes (16.7%) in its lower third (≤ ₹1,010.90) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹950.10 on 2026-12-02, 11.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 87.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹950.10 against the base's midpoint ₹1,075.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹950.10 against the 10-week average ₹1,020.20 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 16.0% from the pivot ₹1,131.40 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,131.40 is 10.9% below the left peak ₹1,269.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 19.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, upper half, above 10wk, handle drop |
| 2025-12-18 | 14.8% | Cup without a handle: the right side ran past the left peak ₹934.00 on 2026-02-03 without a pullback of a week | no | vs market, rounded, base length |
| 2026-02-03 | 10.4% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-07-02 | 12.5% | Breakout on 2026-08-19 over the pivot ₹1,215.00 on volume +61.5% vs normal; last close ₹977.55, -19.5% from the pivot — since fallen below the handle's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-11-13 | 16.0% | Cup forming — right side not yet recovered: 13.6% below the left peak, 16.0% deep so far | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
