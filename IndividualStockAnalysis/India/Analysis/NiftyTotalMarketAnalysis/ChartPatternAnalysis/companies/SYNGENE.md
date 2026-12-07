# SYNGENE — Syngene International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-28 over the pivot ₹405.40 on volume +4386.3% vs normal; last close ₹467.00, +15.2% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/SYNGENE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹467.00 | ₹678.95 | ₹344.45 | 31.2% | ₹419.63 | ₹414.79 | 1,682,268 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-26 | ₹419.50 | |
| Cup low | 2026-10-09 | ₹344.45 | 17.9% below the peak |
| Handle starts (the pivot) | 2026-10-21 | ₹405.40 | 3.4% below the left peak |
| Handle low | 2026-10-26 | ₹358.25 | 11.6% below the pivot |
| Breakout | 2026-10-28 | ₹410.85 | volume 35,180,204 |
| Last close | 2026-12-07 | ₹467.00 | +15.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.7% under the year's high ₹684.60 (2025-08-19) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹375.25 (2026-07-30) to ₹419.50 (2026-08-26) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 11.4%, 11.9%, 15.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 54.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.9% from the left peak ₹419.50 (2026-08-26) to the low ₹344.45 (2026-10-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.9% against the Nifty 500's 8.2% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 8 weekly closes (37.5%) in its lower third (≤ ₹369.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-08-26 to 2026-10-28 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-10-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹358.25 on 2026-10-26, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹358.25 against the base's midpoint ₹381.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹358.25 against the 10-week average ₹375.09 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.6% from the pivot ₹405.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹405.40 is 3.4% below the left peak ₹419.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +4386.3% against the 50-day average on 2026-10-28 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹410.85, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 49.3% | Cup forming — right side not yet recovered: 31.2% below the left peak, 49.3% deep so far | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-04-30 | 15.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
