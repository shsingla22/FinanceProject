# CREDITACC — CreditAccess Grameen Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-24 over the pivot ₹1,442.00 on volume +238.0% vs normal; last close ₹930.40, -35.5% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, base length, upper half.

![weekly chart](../charts/CREDITACC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹930.40 | ₹1,634.00 | ₹926.00 | 43.1% | ₹1,061.15 | ₹1,301.80 | 502,981 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-05 | ₹1,568.00 | |
| Cup low | 2026-06-08 | ₹1,229.10 | 21.6% below the peak |
| Handle starts (the pivot) | 2026-06-17 | ₹1,442.00 | 8.0% below the left peak |
| Handle low | 2026-06-23 | ₹1,366.00 | 5.3% below the pivot |
| Breakout | 2026-06-24 | ₹1,460.30 | volume 2,023,556 |
| Last close | 2026-12-07 | ₹930.40 | -35.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.3% from ₹1,072.10 (2025-05-09) to ₹1,568.00 (2026-05-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 8.5%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 24.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.6% from the left peak ₹1,568.00 (2026-05-05) to the low ₹1,229.10 (2026-06-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.6% against the Nifty 500's 4.5% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 7 weekly closes (71.4%) in its lower third (≤ ₹1,342.07) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-05-05 to 2026-06-24 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-06-17 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,366.00 on 2026-06-23, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 22.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,366.00 against the base's midpoint ₹1,398.55 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,366.00 against the 10-week average ₹1,327.05 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.3% from the pivot ₹1,442.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,442.00 is 8.0% below the left peak ₹1,568.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +238.0% against the 50-day average on 2026-06-24 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,460.30, +1.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-22 | 18.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-07-31 | 43.3% | Cup forming — right side not yet recovered: 43.1% below the left peak, 43.3% deep so far | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
