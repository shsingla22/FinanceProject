# STLTECH — Sterlite Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/STLTECH.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹605.30 | ₹1,051.10 | ₹84.60 | 42.4% | ₹743.13 | ₹684.53 | 2,540,382 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-06 | ₹1,051.10 | |
| Cup low | 2026-10-23 | ₹760.85 | 27.6% below the peak |
| Handle starts (the pivot) | 2026-10-28 | ₹936.40 | 10.9% below the left peak |
| Handle low | 2026-11-03 | ₹747.50 | 20.2% below the pivot |
| Last close | 2026-12-07 | ₹605.30 | -35.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 1142.4% from ₹84.60 (2026-01-27) to ₹1,051.10 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 7.5%; the stock's usual weekly range 12.5%); ranges 18.3%, 18.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 93.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 27.6% from the left peak ₹1,051.10 (2026-10-06) to the low ₹760.85 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 27.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.6% against the Nifty 500's 3.8% over the same weeks: 7.3x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹857.60) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-10-06 to 2026-11-03 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-10-28 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹747.50 on 2026-11-03, 9.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 48.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹747.50 against the base's midpoint ₹905.97 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹747.50 against the 10-week average ₹854.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 20.2% from the pivot ₹936.40 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹936.40 is 10.9% below the left peak ₹1,051.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-22 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-03-12 | 16.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-06-05 | 18.6% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
