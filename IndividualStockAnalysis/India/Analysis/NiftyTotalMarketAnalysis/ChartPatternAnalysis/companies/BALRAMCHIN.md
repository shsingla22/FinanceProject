# BALRAMCHIN — Balrampur Chini Mills Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-01 over the pivot ₹691.40 on volume -7.4% vs normal; last close ₹690.55, -0.1% from the pivot.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, breakout volume.

![weekly chart](../charts/BALRAMCHIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹690.55 | ₹780.95 | ₹393.55 | 11.6% | ₹663.46 | ₹626.14 | 1,416,510 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-14 | ₹736.00 | |
| Cup low | 2026-11-02 | ₹580.70 | 21.1% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹691.40 | 6.1% below the left peak |
| Handle low | 2026-11-25 | ₹609.00 | 11.9% below the pivot |
| Breakout | 2026-12-01 | ₹691.65 | volume 1,142,012 |
| Last close | 2026-12-07 | ₹690.55 | -0.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.8% under the year's high ₹780.95 (2026-08-20); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 87.0% from ₹393.55 (2026-01-21) to ₹736.00 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 16.5%, 4.1%, 6.8%, 10.5%, 10.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 40.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.1% from the left peak ₹736.00 (2026-10-14) to the low ₹580.70 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.1% against the Nifty 500's 3.8% over the same weeks: 5.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 4 weekly closes (25.0%) in its lower third (≤ ₹632.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-10-14 to 2026-12-01 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹609.00 on 2026-11-25, 8.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 11.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹609.00 against the base's midpoint ₹658.35 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹609.00 against the 10-week average ₹651.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.9% from the pivot ₹691.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹691.40 is 6.1% below the left peak ₹736.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -7.4% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹691.65, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-18 | 14.1% | Cup without a handle: the right side ran past the left peak ₹458.00 on 2026-02-10 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-03-11 | 11.9% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-08-20 | 18.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
