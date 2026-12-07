# PGEL — PG Electroplast Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 10 sessions; pivot ₹600.55 is 6.5% above the last close ₹563.70.** Does not qualify — fails clear uptrend, vs market, rounded.

![weekly chart](../charts/PGEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹563.70 | ₹644.40 | ₹436.55 | 12.5% | ₹543.46 | ₹548.75 | 1,701,674 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-07 | ₹643.95 | |
| Cup low | 2026-10-26 | ₹454.50 | 29.4% below the peak |
| Handle starts (the pivot) | 2026-11-23 | ₹600.55 | 6.7% below the left peak |
| Handle low | 2026-12-07 | ₹556.05 | 7.4% below the pivot |
| Last close | 2026-12-07 | ₹563.70 | -6.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.8% under the year's high ₹823.50 (2025-07-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.5% from ₹436.55 (2026-04-06) to ₹643.95 (2026-08-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 6.4%, 10.8%, 7.4%, 5.8%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 29.4% from the left peak ₹643.95 (2026-08-07) to the low ₹454.50 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 29.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.4% against the Nifty 500's 9.8% over the same weeks: 3.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 15 weekly closes (20.0%) in its lower third (≤ ₹517.65) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.0 months, 2026-08-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-11-23 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹556.05 on 2026-12-07, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 67.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹556.05 against the base's midpoint ₹549.23 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹556.05 against the 10-week average ₹543.46 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.4% from the pivot ₹600.55 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹600.55 is 6.7% below the left peak ₹643.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-20 | 13.7% | Cup without a handle: the right side ran past the left peak ₹597.90 on 2026-01-05 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2025-11-21 | 14.2% | Breakout on 2026-01-02 over the pivot ₹593.35 on volume +80.0% vs normal; last close ₹563.70, -5.0% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |
| 2026-01-05 | 21.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-27 | 31.2% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-22 | 10.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
