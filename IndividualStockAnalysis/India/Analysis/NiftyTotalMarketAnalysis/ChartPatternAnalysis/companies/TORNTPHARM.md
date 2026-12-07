# TORNTPHARM — Torrent Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹5,176.60 is 3.5% above the last close ₹5,001.50.** Does not qualify — fails rounded, shakeout.

![weekly chart](../charts/TORNTPHARM.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,001.50 | ₹5,250.00 | ₹3,688.80 | 4.7% | ₹4,752.21 | ₹4,766.54 | 389,062 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-03 | ₹5,250.00 | |
| Cup low | 2026-10-26 | ₹4,466.80 | 14.9% below the peak |
| Handle starts (the pivot) | 2026-11-30 | ₹5,176.60 | 1.4% below the left peak |
| Handle low | 2026-12-07 | ₹4,931.50 | 4.7% below the pivot |
| Last close | 2026-12-07 | ₹5,001.50 | -3.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.8% from ₹3,480.60 (2025-10-14) to ₹5,250.00 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 7.1%, 4.8%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 58.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.9% from the left peak ₹5,250.00 (2026-08-03) to the low ₹4,466.80 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.9% against the Nifty 500's 10.0% over the same weeks: 1.5x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 17 weekly closes (35.3%) in its lower third (≤ ₹4,727.87) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.1 months, 2026-08-03 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,931.50 on 2026-12-07, 0.1% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 74.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,931.50 against the base's midpoint ₹4,858.40 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,931.50 against the 10-week average ₹4,752.21 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.7% from the pivot ₹5,176.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,176.60 is 1.4% below the left peak ₹5,250.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-19 | 10.0% | Cup without a handle: the right side ran past the left peak ₹4,107.20 on 2026-02-16 without a pullback of a week | no | depth, vs market, rounded, base length |
| 2026-03-13 | 13.6% | Breakout on 2026-05-25 over the pivot ₹4,555.10 on volume +183.8% vs normal; last close ₹5,001.50, +9.8% from the pivot | no | rounded, base length, shakeout, no wedge |
| 2026-05-25 | 10.0% | Cup without a handle: the right side ran past the left peak ₹4,712.90 on 2026-07-07 without a pullback of a week | no | depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
