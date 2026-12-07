# CESC — CESC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-16 over the pivot ₹165.60 on volume +174.2% vs normal; last close ₹125.95, -23.9% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, rounded, upper half, above 10wk, no wedge.

![weekly chart](../charts/CESC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹125.95 | ₹204.50 | ₹122.05 | 38.4% | ₹128.36 | ₹149.80 | 2,410,759 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-12-03 | ₹178.42 | |
| Cup low | 2026-01-27 | ₹138.12 | 22.6% below the peak |
| Handle starts (the pivot) | 2026-03-13 | ₹165.60 | 7.2% below the left peak |
| Handle low | 2026-03-23 | ₹147.11 | 11.2% below the pivot |
| Breakout | 2026-04-16 | ₹170.48 | volume 6,197,285 |
| Last close | 2026-12-07 | ₹125.95 | -23.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.5% under the year's high ₹203.80 (2024-12-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.9% from ₹119.00 (2025-02-17) to ₹178.42 (2025-12-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 11.0%, 6.2%, 5.4%, 4.7%, 4.5%, 12.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 89.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-02-01, 2026-02-06, 2026-03-13, 2026-04-17); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.6% from the left peak ₹178.42 (2025-12-03) to the low ₹138.12 (2026-01-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.6% against the Nifty 500's 5.8% over the same weeks: 3.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 13 weekly closes (23.1%) in its lower third (≤ ₹151.55) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2025-12-03 to 2026-04-16 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-03-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹147.11 on 2026-03-23, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 66.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹147.11 against the base's midpoint ₹158.27 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹147.11 against the 10-week average ₹151.84 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.2% from the pivot ₹165.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹165.60 is 7.2% below the left peak ₹178.42 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +174.2% against the 50-day average on 2026-04-16 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹170.48, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-03-13 | 11.2% | Cup without a handle: the right side ran past the left peak ₹165.60 on 2026-04-16 without a pullback of a week | no | clear uptrend, prior uptrend, depth, base length |
| 2026-05-04 | 40.3% | Cup forming — right side not yet recovered: 38.4% below the left peak, 40.3% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
