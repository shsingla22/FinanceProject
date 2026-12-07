# CPPLUS — Aditya Infotech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹4,430.00 is 4.8% above the last close ₹4,225.60.** Does not qualify — fails vs market, rounded, base length.

![weekly chart](../charts/CPPLUS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,225.60 | ₹4,620.00 | ₹1,348.30 | 8.5% | ₹4,097.19 | ₹3,693.91 | 304,179 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-14 | ₹4,620.00 | |
| Cup low | 2026-11-02 | ₹3,619.30 | 21.7% below the peak |
| Handle starts (the pivot) | 2026-11-30 | ₹4,430.00 | 4.1% below the left peak |
| Handle low | 2026-12-07 | ₹4,123.00 | 6.9% below the pivot |
| Last close | 2026-12-07 | ₹4,225.60 | -4.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 254.3% from ₹1,304.00 (2025-10-31) to ₹4,620.00 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 19.0%, 5.8%, 5.4%, 7.6%, 6.4%, 3.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 76.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.7% from the left peak ₹4,620.00 (2026-10-14) to the low ₹3,619.30 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.7% against the Nifty 500's 3.8% over the same weeks: 5.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹3,952.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,123.00 on 2026-12-07, 2.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,123.00 against the base's midpoint ₹4,119.65 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,123.00 against the 10-week average ₹4,097.19 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.9% from the pivot ₹4,430.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,430.00 is 4.1% below the left peak ₹4,620.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-19 | 16.9% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2025-12-22 | 16.1% | Cup without a handle: the right side ran past the left peak ₹1,607.90 on 2026-02-16 without a pullback of a week | no | vs market, base length |
| 2026-03-02 | 12.0% | Cup without a handle: the right side ran past the left peak ₹1,759.00 on 2026-03-25 without a pullback of a week | no | vs market, rounded, base length |
| 2026-07-16 | 12.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-08-13 | 20.6% | Cup without a handle: the right side ran past the left peak ₹4,094.00 on 2026-10-09 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
