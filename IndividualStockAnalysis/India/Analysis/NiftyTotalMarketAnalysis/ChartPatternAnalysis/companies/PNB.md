# PNB — Punjab National Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-05 over the pivot ₹125.22 on volume +94.7% vs normal; last close ₹151.80, +21.2% from the pivot.** Does not qualify — fails base length, no wedge.

![weekly chart](../charts/PNB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹151.80 | ₹156.49 | ₹98.50 | 3.0% | ₹134.76 | ₹118.94 | 29,027,321 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-23 | ₹132.73 | |
| Cup low | 2026-05-18 | ₹98.50 | 25.8% below the peak |
| Handle starts (the pivot) | 2026-10-19 | ₹125.22 | 5.7% below the left peak |
| Handle low | 2026-10-26 | ₹118.20 | 5.6% below the pivot |
| Breakout | 2026-11-05 | ₹126.10 | volume 33,275,338 |
| Last close | 2026-12-07 | ₹151.80 | +21.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.8% under the year's high ₹135.15 (2026-01-19); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.3% from ₹85.46 (2025-03-04) to ₹132.73 (2026-02-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.6%, 6.4%, 4.8%, 5.1%, 5.6%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 65.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-10-23); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 25.8% from the left peak ₹132.73 (2026-02-23) to the low ₹98.50 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 25.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.8% against the Nifty 500's 12.6% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 14 of the cup's 25 weekly closes (56.0%) in its lower third (≤ ₹109.91) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 8.4 months, 2026-02-23 to 2026-11-05 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-10-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹118.20 on 2026-10-26, 1.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 130.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹118.20 against the base's midpoint ₹115.61 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹118.20 against the 10-week average ₹116.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.6% from the pivot ₹125.22 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹125.22 is 5.7% below the left peak ₹132.73 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +94.7% against the 50-day average on 2026-11-05 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹126.10, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-19 | 12.6% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk |
| 2026-04-22 | 14.8% | Breakout on 2026-07-20 over the pivot ₹110.50 on volume +510.0% vs normal; last close ₹151.80, +37.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
