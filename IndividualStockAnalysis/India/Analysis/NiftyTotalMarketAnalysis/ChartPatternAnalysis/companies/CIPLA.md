# CIPLA — Cipla Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-05-14 over the pivot ₹1,379.50 on volume +403.3% vs normal; last close ₹1,488.00, +7.9% from the pivot.** Does not qualify — fails prior uptrend, rounded, upper half, above 10wk.

![weekly chart](../charts/CIPLA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,488.00 | ₹1,539.70 | ₹1,165.70 | 3.4% | ₹1,395.35 | ₹1,406.50 | 1,564,432 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-06 | ₹1,539.70 | |
| Cup low | 2026-04-02 | ₹1,165.70 | 24.3% below the peak |
| Handle starts (the pivot) | 2026-05-07 | ₹1,379.50 | 10.4% below the left peak |
| Handle low | 2026-05-13 | ₹1,274.70 | 7.6% below the pivot |
| Breakout | 2026-05-14 | ₹1,436.70 | volume 9,787,344 |
| Last close | 2026-12-07 | ₹1,488.00 | +7.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.0% under the year's high ₹1,673.00 (2025-10-23); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.3% from ₹1,335.00 (2025-04-07) to ₹1,539.70 (2026-01-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 2.3%; the stock's usual weekly range 3.8%); ranges 4.9%, 11.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-27) traded 69.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-15); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.3% from the left peak ₹1,539.70 (2026-01-06) to the low ₹1,165.70 (2026-04-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 14.5% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 18 weekly closes (27.8%) in its lower third (≤ ₹1,290.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.2 months, 2026-01-06 to 2026-05-14 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-05-07 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,274.70 on 2026-05-13, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 58.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,274.70 against the base's midpoint ₹1,352.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,274.70 against the 10-week average ₹1,275.53 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.6% from the pivot ₹1,379.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,379.50 is 10.4% below the left peak ₹1,539.70 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +403.3% against the 50-day average on 2026-05-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,436.70, +4.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-23 | 30.3% | Handle stalled — no breakout in twelve weeks | no | prior uptrend, rounded, base length, handle length, upper half, above 10wk |
| 2026-07-29 | 13.4% | Right side at the high — handle not yet formed | no | clear uptrend, prior uptrend, rounded, handle length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
