# MEDPLUS — Medplus Health Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-01-05 over the pivot ₹829.90 on volume -76.6% vs normal; last close ₹602.35, -27.4% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk, breakout volume.

![weekly chart](../charts/MEDPLUS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹602.35 | ₹1,022.20 | ₹565.60 | 41.1% | ₹606.74 | ₹706.55 | 199,600 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-03 | ₹868.00 | |
| Cup low | 2025-11-11 | ₹749.45 | 13.7% below the peak |
| Handle starts (the pivot) | 2025-12-22 | ₹829.90 | 4.4% below the left peak |
| Handle low | 2026-01-02 | ₹788.00 | 5.0% below the pivot |
| Breakout | 2026-01-05 | ₹832.50 | volume 83,097 |
| Last close | 2026-12-07 | ₹602.35 | -27.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.0% under the year's high ₹1,045.30 (2025-05-28) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.5% from ₹636.10 (2024-10-30) to ₹868.00 (2025-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 5.2%, 4.2%, 4.1%, 4.8%, 4.1%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-28) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.7% from the left peak ₹868.00 (2025-11-03) to the low ₹749.45 (2025-11-11) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.7% against the Nifty 500's 1.2% over the same weeks: 10.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 3 weekly closes (100.0%) in its lower third (≤ ₹788.97) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2025-11-03 to 2026-01-05 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2025-12-22 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹788.00 on 2026-01-02, 1.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 15.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹788.00 against the base's midpoint ₹808.73 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹788.00 against the 10-week average ₹796.63 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.0% from the pivot ₹829.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹829.90 is 4.4% below the left peak ₹868.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -76.6% against the 50-day average on 2026-01-05 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹832.50, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-10 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-21 | 44.7% | Cup forming — right side not yet recovered: 41.1% below the left peak, 44.7% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
