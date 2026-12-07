# GAEL — Gujarat Ambuja Exports Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-01 over the pivot ₹138.00 on volume -14.4% vs normal; last close ₹137.51, -0.4% from the pivot.** Does not qualify — fails rounded, base length, upper half, above 10wk, breakout volume.

![weekly chart](../charts/GAEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹137.51 | ₹184.99 | ₹110.85 | 25.7% | ₹148.69 | ₹157.38 | 740,887 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-23 | ₹149.11 | |
| Cup low | 2026-03-16 | ₹122.21 | 18.0% below the peak |
| Handle starts (the pivot) | 2026-03-18 | ₹138.00 | 7.5% below the left peak |
| Handle low | 2026-03-24 | ₹127.16 | 7.9% below the pivot |
| Breakout | 2026-04-01 | ₹139.37 | volume 793,003 |
| Last close | 2026-12-07 | ₹137.51 | -0.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 51.0% from ₹98.72 (2025-03-03) to ₹149.11 (2026-02-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 11.7%, 5.8%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 77.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.0% from the left peak ₹149.11 (2026-02-23) to the low ₹122.21 (2026-03-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 8.9% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹131.18) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.2 months, 2026-02-23 to 2026-04-01 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-03-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹127.16 on 2026-03-24, 2.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹127.16 against the base's midpoint ₹135.66 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹127.16 against the 10-week average ₹135.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.9% from the pivot ₹138.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹138.00 is 7.5% below the left peak ₹149.11 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -14.4% against the 50-day average on 2026-04-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹139.37, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-05-11 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-06-29 | 17.9% | Cup without a handle: the right side ran past the left peak ₹167.70 on 2026-07-30 without a pullback of a week | no | vs market, rounded, base length |
| 2026-08-21 | 10.5% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, upper half |
| 2026-10-14 | 26.5% | Cup forming — right side not yet recovered: 24.1% below the left peak, 26.5% deep so far | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
