# SFL — Sheela Foam Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-08 over the pivot ₹659.00 on volume +297.0% vs normal; last close ₹557.75, -15.4% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, upper half.

![weekly chart](../charts/SFL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹557.75 | ₹832.45 | ₹456.80 | 33.0% | ₹575.07 | ₹651.05 | 186,695 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2025-11-04 | ₹733.10 | |
| Cup low | 2026-03-30 | ₹456.80 | 37.7% below the peak |
| Handle starts (the pivot) | 2026-05-22 | ₹659.00 | 10.1% below the left peak |
| Handle low | 2026-06-02 | ₹590.65 | 10.4% below the pivot |
| Breakout | 2026-06-08 | ₹671.35 | volume 1,460,202 |
| Last close | 2026-12-07 | ₹557.75 | -15.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.8% under the year's high ₹1,058.70 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 18.5% from ₹618.75 (2025-06-04) to ₹733.10 (2025-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 19.5%, 13.8%, 8.8%, 8.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 29.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-15, 2026-05-22); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 37.7% from the left peak ₹733.10 (2025-11-04) to the low ₹456.80 (2026-03-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 37.7% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.7% against the Nifty 500's 14.8% over the same weeks: 2.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 12 of the cup's 28 weekly closes (42.9%) in its lower third (≤ ₹548.90) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.1 months, 2025-11-04 to 2026-06-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 10 sessions (2.0 weeks) from 2026-05-22 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹590.65 on 2026-06-02, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 78.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹590.65 against the base's midpoint ₹594.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹590.65 against the 10-week average ₹564.19 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 10.4% from the pivot ₹659.00 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹659.00 is 10.1% below the left peak ₹733.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +297.0% against the 50-day average on 2026-06-08 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹671.35, +1.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-05 | 28.2% | Breakout on 2026-05-07 over the pivot ₹569.55 on volume +93.5% vs normal; last close ₹557.75, -2.1% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk |
| 2026-07-13 | 11.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-11-23 | 10.5% | Cup forming — right side not yet recovered: 9.0% below the left peak, 10.5% deep so far | no | clear uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
