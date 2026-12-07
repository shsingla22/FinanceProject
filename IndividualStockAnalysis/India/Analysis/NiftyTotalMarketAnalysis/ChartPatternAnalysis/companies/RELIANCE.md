# RELIANCE — Reliance Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹1,401.70 is 4.7% above the last close ₹1,339.00.** Does not qualify — fails prior uptrend, rounded, base length.

![weekly chart](../charts/RELIANCE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,339.00 | ₹1,611.80 | ₹1,152.20 | 16.9% | ₹1,284.08 | ₹1,290.01 | 19,129,955 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-05 | ₹1,473.40 | |
| Cup low | 2026-10-13 | ₹1,152.20 | 21.8% below the peak |
| Handle starts (the pivot) | 2026-11-26 | ₹1,401.70 | 4.9% below the left peak |
| Handle low | 2026-12-07 | ₹1,319.30 | 5.9% below the pivot |
| Last close | 2026-12-07 | ₹1,339.00 | -4.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹1,611.80 (2026-01-05); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.2% from ₹1,290.00 (2026-04-06) to ₹1,473.40 (2026-05-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.2%; the stock's usual weekly range 3.7%); ranges 8.4%, 3.4%, 3.6%, 4.0%, 5.1%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 64.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.8% from the left peak ₹1,473.40 (2026-05-05) to the low ₹1,152.20 (2026-10-13) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.8% against the Nifty 500's 9.2% over the same weeks: 2.4x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 27 weekly closes (29.6%) in its lower third (≤ ₹1,259.27) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 7.1 months, 2026-05-05 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,319.30 on 2026-12-07, 3.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,319.30 against the base's midpoint ₹1,312.80 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,319.30 against the 10-week average ₹1,284.08 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.9% from the pivot ₹1,401.70 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,401.70 is 4.9% below the left peak ₹1,473.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 17.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-03 | 12.3% | Base failed — the handle broke the cup's low | no | rounded, base length, upper half, above 10wk |
| 2026-07-20 | 14.4% | Cup without a handle: the right side ran past the left peak ₹1,345.90 on 2026-11-23 without a pullback of a week | no | clear uptrend, prior uptrend, rounded |
| 2026-09-04 | 13.6% | Cup without a handle: the right side ran past the left peak ₹1,333.00 on 2026-11-17 without a pullback of a week | no | clear uptrend, prior uptrend, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
