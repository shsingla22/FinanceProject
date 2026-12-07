# BSE — BSE Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-08 over the pivot ₹3,009.00 on volume +106.9% vs normal; last close ₹4,078.90, +35.6% from the pivot.** Does not qualify — fails vs market, base length, upper half, above 10wk, no wedge.

![weekly chart](../charts/BSE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,078.90 | ₹4,446.80 | ₹2,377.40 | 8.3% | ₹3,705.54 | ₹3,648.75 | 4,525,640 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-11 | ₹3,227.00 | |
| Cup low | 2026-03-04 | ₹2,537.00 | 21.4% below the peak |
| Handle starts (the pivot) | 2026-03-18 | ₹3,009.00 | 6.8% below the left peak |
| Handle low | 2026-03-30 | ₹2,676.60 | 11.0% below the pivot |
| Breakout | 2026-04-08 | ₹3,163.60 | volume 10,418,736 |
| Last close | 2026-12-07 | ₹4,078.90 | +35.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 162.9% from ₹1,227.33 (2025-03-11) to ₹3,227.00 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 9.1%, 8.3%, 7.6%, 7.8%, 15.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 74.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.4% from the left peak ₹3,227.00 (2026-02-11) to the low ₹2,537.00 (2026-03-04) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 5.8% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 5 weekly closes (60.0%) in its lower third (≤ ₹2,767.00) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 1.8 months, 2026-02-11 to 2026-04-08 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-03-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,676.60 on 2026-03-30, 3.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 77.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,676.60 against the base's midpoint ₹2,882.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,676.60 against the 10-week average ₹2,776.50 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.0% from the pivot ₹3,009.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,009.00 is 6.8% below the left peak ₹3,227.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +106.9% against the 50-day average on 2026-04-08 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹3,163.60, +5.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-20 | 13.1% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-05-27 | 14.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-09-07 | 11.2% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
