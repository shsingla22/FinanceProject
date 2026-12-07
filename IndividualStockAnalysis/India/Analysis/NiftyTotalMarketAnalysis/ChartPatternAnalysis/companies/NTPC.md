# NTPC — NTPC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-01-29 over the pivot ₹354.80 on volume +129.6% vs normal; last close ₹328.75, -7.3% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market.

![weekly chart](../charts/NTPC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹328.75 | ₹414.40 | ₹292.05 | 20.7% | ₹317.52 | ₹336.84 | 9,903,605 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-09-25 | ₹350.80 | |
| Cup low | 2025-12-09 | ₹315.55 | 10.0% below the peak |
| Handle starts (the pivot) | 2026-01-05 | ₹354.80 | -1.1% below the left peak |
| Handle low | 2026-01-12 | ₹333.70 | 5.9% below the pivot |
| Breakout | 2026-01-29 | ₹358.15 | volume 21,557,720 |
| Last close | 2026-12-07 | ₹328.75 | -7.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.8% under the year's high ₹448.45 (2024-09-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.8% from ₹292.80 (2025-02-17) to ₹350.80 (2025-09-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 8.5%, 6.1%, 5.9%, 3.6%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-12-26) traded 58.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-01-02, 2026-02-01); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.0% from the left peak ₹350.80 (2025-09-25) to the low ₹315.55 (2025-12-09) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.0% against the Nifty 500's 1.9% over the same weeks: 5.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 15 weekly closes (46.7%) in its lower third (≤ ₹327.30) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2025-09-25 to 2026-01-29 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-01-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹333.70 on 2026-01-12, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 92.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹333.70 against the base's midpoint ₹333.18 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹333.70 against the 10-week average ₹329.94 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.9% from the pivot ₹354.80 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹354.80 is -1.1% ABOVE the left peak ₹350.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +129.6% against the 50-day average on 2026-01-29 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹358.15, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-03-13 | 10.8% | Cup without a handle: the right side ran past the left peak ₹394.50 on 2026-04-22 without a pullback of a week | no | prior uptrend, depth, rounded, base length |
| 2026-04-27 | 29.5% | Cup forming — right side not yet recovered: 20.7% below the left peak, 29.5% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
