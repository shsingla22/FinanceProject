# UNIONBANK — Union Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-29 over the pivot ₹186.00 on volume +85.4% vs normal; last close ₹212.20, +14.1% from the pivot.** Does not qualify — fails rounded, base length, shakeout, upper half, above 10wk.

![weekly chart](../charts/UNIONBANK.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹212.20 | ₹219.72 | ₹145.87 | 3.4% | ₹195.03 | ₹181.14 | 15,872,711 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-26 | ₹192.33 | |
| Cup low | 2026-10-01 | ₹164.81 | 14.3% below the peak |
| Handle starts (the pivot) | 2026-10-21 | ₹186.00 | 3.3% below the left peak |
| Handle low | 2026-10-26 | ₹177.30 | 4.7% below the pivot |
| Breakout | 2026-10-29 | ₹186.50 | volume 21,384,859 |
| Last close | 2026-12-07 | ₹212.20 | +14.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.4% under the year's high ₹205.49 (2026-02-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.3% from ₹124.64 (2025-08-29) to ₹192.33 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 7.6%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 88.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-23, 2026-10-30); 1 such down week(s) (2026-10-16) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.3% from the left peak ₹192.33 (2026-08-26) to the low ₹164.81 (2026-10-01) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 7.2% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹173.98) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.1 months, 2026-08-26 to 2026-10-29 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-10-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹177.30 on 2026-10-26, 0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 150.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹177.30 against the base's midpoint ₹178.57 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹177.30 against the 10-week average ₹178.05 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.7% from the pivot ₹186.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹186.00 is 3.3% below the left peak ₹192.33 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +85.4% against the 50-day average on 2026-10-29 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹186.50, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-27 | 20.6% | Base failed — the handle broke the cup's low | no | base length, upper half, above 10wk, handle drop |
| 2026-04-22 | 20.8% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |
| 2026-06-18 | 13.6% | Breakout on 2026-08-06 over the pivot ₹179.40 on volume +23.7% vs normal; last close ₹212.20, +18.3% from the pivot | no | clear uptrend, vs market, rounded, base length, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
