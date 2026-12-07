# PFOCUS — Prime Focus Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 51 sessions; pivot ₹362.80 is 55.8% above the last close ₹232.87.** Does not qualify — fails vs market, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/PFOCUS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹232.87 | ₹367.00 | ₹168.20 | 36.5% | ₹262.74 | ₹270.36 | 4,730,720 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-17 | ₹367.00 | |
| Cup low | 2026-06-24 | ₹202.54 | 44.8% below the peak |
| Handle starts (the pivot) | 2026-09-23 | ₹362.80 | 1.1% below the left peak |
| Handle low | 2026-12-01 | ₹222.20 | 38.8% below the pivot |
| Last close | 2026-12-07 | ₹232.87 | -35.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 314.9% from ₹88.45 (2025-04-09) to ₹367.00 (2026-04-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 7.0%; the stock's usual weekly range 11.7%); ranges 11.5%, 9.8%, 17.7%, 10.5%, 10.7%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 30.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-08-21, 2026-09-18, 2026-10-16); 4 such down week(s) (2026-07-31, 2026-09-25, 2026-10-01, 2026-10-09) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 44.8% from the left peak ₹367.00 (2026-04-17) to the low ₹202.54 (2026-06-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 44.8% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.8% against the Nifty 500's 4.7% over the same weeks: 9.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 22 weekly closes (40.9%) in its lower third (≤ ₹257.36) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.7 months, 2026-04-17 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 51 sessions (10.2 weeks) from 2026-09-23 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹222.20 on 2026-12-01, 27.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 237.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹222.20 against the base's midpoint ₹284.77 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹222.20 against the 10-week average ₹269.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 38.8% from the pivot ₹362.80 (a big cup: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹362.80 is 1.1% below the left peak ₹367.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-19 | 16.7% | Breakout on 2026-03-24 over the pivot ₹288.80 on volume +17.2% vs normal; last close ₹232.87, -19.4% from the pivot — since fallen below the handle's low | no | vs market, rounded, base length, upper half, handle drop, breakout volume |
| 2026-07-29 | 11.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, handle drop |
| 2026-09-23 | 38.8% | Cup forming — right side not yet recovered: 35.8% below the left peak, 38.8% deep so far | no | vs market, base length |
| 2026-11-05 | 16.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
