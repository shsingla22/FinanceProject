# KFINTECH — Kfin Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹985.00 on volume +418.9% vs normal; last close ₹972.00, -1.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded.

![weekly chart](../charts/KFINTECH.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹972.00 | ₹1,115.80 | ₹784.00 | 12.9% | ₹912.20 | ₹901.09 | 1,058,043 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-21 | ₹992.40 | |
| Cup low | 2026-10-26 | ₹784.00 | 21.0% below the peak |
| Handle starts (the pivot) | 2026-11-17 | ₹985.00 | 0.7% below the left peak |
| Handle low | 2026-11-20 | ₹914.70 | 7.1% below the pivot |
| Breakout | 2026-11-26 | ₹995.00 | volume 4,731,025 |
| Last close | 2026-12-07 | ₹972.00 | -1.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.3% under the year's high ₹1,215.00 (2025-10-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.4% from ₹784.95 (2026-05-18) to ₹992.40 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 12.6%, 9.7%, 6.9%, 7.5%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 58.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.0% from the left peak ₹992.40 (2026-08-21) to the low ₹784.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.0% against the Nifty 500's 9.2% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 11 weekly closes (36.4%) in its lower third (≤ ₹853.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.2 months, 2026-08-21 to 2026-11-26 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹914.70 on 2026-11-20, 1.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 77.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹914.70 against the base's midpoint ₹888.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹914.70 against the 10-week average ₹882.98 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.1% from the pivot ₹985.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹985.00 is 0.7% below the left peak ₹992.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +418.9% against the 50-day average on 2026-11-26 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹995.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-24 | 11.6% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk |
| 2026-02-17 | 18.4% | Base failed — the handle broke the cup's low | no | clear uptrend, base length, upper half, above 10wk, handle drop |
| 2026-04-22 | 14.8% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
