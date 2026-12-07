# TIMETECHNO — Time Technoplast Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails clear uptrend, vs market, rounded, handle length.

![weekly chart](../charts/TIMETECHNO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹201.92 | ₹218.60 | ₹153.60 | 7.6% | ₹183.91 | ₹185.04 | 3,033,937 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-29 | ₹217.19 | |
| Cup low | 2026-10-26 | ₹153.60 | 29.3% below the peak |
| Handle starts (the pivot) | 2026-12-02 | ₹218.60 | -0.6% below the left peak |
| Handle low | 2026-12-07 | ₹200.69 | 8.2% below the pivot |
| Last close | 2026-12-07 | ₹201.92 | -7.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.8% under the year's high ₹249.15 (2025-09-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.0% from ₹154.00 (2026-03-23) to ₹217.19 (2026-07-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 15.1%, 4.7%, 7.9%, 8.3%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 36.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.3% from the left peak ₹217.19 (2026-07-29) to the low ₹153.60 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.3% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 16 weekly closes (12.5%) in its lower third (≤ ₹174.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.3 months, 2026-07-29 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 4 sessions (0.8 weeks) from 2026-12-02 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹200.69 on 2026-12-07, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹200.69 against the base's midpoint ₹185.39 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹200.69 against the 10-week average ₹183.91 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.2% from the pivot ₹218.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹218.60 is -0.6% ABOVE the left peak ₹217.19 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-20 | 25.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2026-01-02 | 15.5% | Cup without a handle: the right side ran past the left peak ₹199.40 on 2026-02-13 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-02-13 | 25.7% | Cup without a handle: the right side ran past the left peak ₹207.40 on 2026-07-20 without a pullback of a week | no | clear uptrend |
| 2026-04-20 | 15.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
