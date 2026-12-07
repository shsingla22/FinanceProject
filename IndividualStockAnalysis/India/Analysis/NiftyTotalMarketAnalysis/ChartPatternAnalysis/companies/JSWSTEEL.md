# JSWSTEEL — JSW Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹1,370.00 is 1.7% above the last close ₹1,346.90.** Does not qualify — fails rounded.

![weekly chart](../charts/JSWSTEEL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,346.90 | ₹1,370.00 | ₹1,073.20 | 1.7% | ₹1,282.36 | ₹1,276.16 | 2,248,839 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-27 | ₹1,351.00 | |
| Cup low | 2026-10-14 | ₹1,158.00 | 14.3% below the peak |
| Handle starts (the pivot) | 2026-11-08 | ₹1,370.00 | -1.4% below the left peak |
| Handle low | 2026-11-25 | ₹1,283.50 | 6.3% below the pivot |
| Last close | 2026-12-07 | ₹1,346.90 | -1.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹1,022.30 (2025-08-29) to ₹1,351.00 (2026-08-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 9.2%, 2.3%, 4.8%, 3.7%, 4.8%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 87.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16, 2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.3% from the left peak ₹1,351.00 (2026-08-27) to the low ₹1,158.00 (2026-10-14) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 8.1% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹1,222.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-27 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,283.50 on 2026-11-25, 3.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 73.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,283.50 against the base's midpoint ₹1,254.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,283.50 against the 10-week average ₹1,266.44 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.3% from the pivot ₹1,370.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,370.00 is -1.4% ABOVE the left peak ₹1,351.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-29 | 12.3% | Breakout on 2026-01-27 over the pivot ₹1,201.90 on volume +121.0% vs normal; last close ₹1,346.90, +12.1% from the pivot | no | vs market, rounded |
| 2026-02-25 | 14.2% | Breakout on 2026-08-05 over the pivot ₹1,328.00 on volume +36.2% vs normal; last close ₹1,346.90, +1.4% from the pivot | no | handle length, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
