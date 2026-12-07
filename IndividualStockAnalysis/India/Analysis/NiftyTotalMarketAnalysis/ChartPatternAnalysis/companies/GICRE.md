# GICRE — General Insurance Corporation of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-01 over the pivot ₹376.40 on volume +58.2% vs normal; last close ₹331.20, -12.0% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/GICRE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹331.20 | ₹417.95 | ₹308.00 | 20.8% | ₹328.60 | ₹349.71 | 726,942 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-10 | ₹400.30 | |
| Cup low | 2026-03-09 | ₹350.25 | 12.5% below the peak |
| Handle starts (the pivot) | 2026-03-18 | ₹376.40 | 6.0% below the left peak |
| Handle low | 2026-03-30 | ₹351.20 | 6.7% below the pivot |
| Breakout | 2026-04-01 | ₹380.10 | volume 747,861 |
| Last close | 2026-12-07 | ₹331.20 | -12.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.8% under the year's high ₹453.80 (2025-04-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.0% from ₹351.00 (2025-03-04) to ₹400.30 (2026-02-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 6.6%, 4.1%, 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 57.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.5% from the left peak ₹400.30 (2026-02-10) to the low ₹350.25 (2026-03-09) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.5% against the Nifty 500's 7.3% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 6 weekly closes (33.3%) in its lower third (≤ ₹366.93) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-02-10 to 2026-04-01 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-03-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹351.20 on 2026-03-30, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 68.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹351.20 against the base's midpoint ₹375.27 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹351.20 against the 10-week average ₹373.34 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.7% from the pivot ₹376.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹376.40 is 6.0% below the left peak ₹400.30 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +58.2% against the 50-day average on 2026-04-01 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹380.10, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-14 | 10.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-16 | 11.7% | Base failed — the handle broke the cup's low | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
