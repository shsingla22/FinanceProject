# RVNL — Rail Vikas Nigam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹220.32 is 18.4% above the last close ₹186.10.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/RVNL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹186.10 | ₹400.70 | ₹177.86 | 53.6% | ₹189.85 | ₹214.95 | 6,905,513 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-07 | ₹236.76 | |
| Cup low | 2026-10-26 | ₹177.86 | 24.9% below the peak |
| Handle starts (the pivot) | 2026-11-11 | ₹220.32 | 6.9% below the left peak |
| Handle low | 2026-11-25 | ₹184.00 | 16.5% below the pivot |
| Last close | 2026-12-07 | ₹186.10 | -15.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.9% under the year's high ₹400.70 (2025-12-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 7.5% from ₹220.16 (2026-07-28) to ₹236.76 (2026-08-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 14.3%, 6.6%, 6.3%, 5.8%, 1.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 51.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.9% from the left peak ₹236.76 (2026-08-07) to the low ₹177.86 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.9% against the Nifty 500's 9.8% over the same weeks: 2.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 15 weekly closes (33.3%) in its lower third (≤ ₹197.49) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹184.00 on 2026-11-25, 7.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 98.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹184.00 against the base's midpoint ₹207.31 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹184.00 against the 10-week average ₹192.49 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 16.5% from the pivot ₹220.32 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹220.32 is 6.9% below the left peak ₹236.76 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-17 | 18.6% | Cup without a handle: the right side ran past the left peak ₹369.85 on 2025-12-26 without a pullback of a week | no | clear uptrend, prior uptrend, vs market |
| 2026-11-11 | 16.5% | Cup forming — right side not yet recovered: 15.5% below the left peak, 16.5% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
