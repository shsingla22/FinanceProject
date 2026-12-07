# TITAN — Titan Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 7 sessions; pivot ₹4,806.10 is 2.9% above the last close ₹4,668.40.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/TITAN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,668.40 | ₹5,186.70 | ₹3,751.00 | 10.0% | ₹4,596.51 | ₹4,633.04 | 1,017,897 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-11 | ₹5,056.60 | |
| Cup low | 2026-11-20 | ₹4,524.00 | 10.5% below the peak |
| Handle starts (the pivot) | 2026-11-27 | ₹4,806.10 | 5.0% below the left peak |
| Handle low | 2026-12-03 | ₹4,538.00 | 5.6% below the pivot |
| Last close | 2026-12-07 | ₹4,668.40 | -2.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 2.5% under the year's high ₹5,186.70 (2026-08-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.1% from ₹3,715.00 (2025-11-04) to ₹5,056.60 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.6%; the stock's usual weekly range 4.4%); ranges 4.2%, 4.8%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 95.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.5% from the left peak ₹5,056.60 (2026-11-11) to the low ₹4,524.00 (2026-11-20) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.5% against the Nifty 500's 1.0% over the same weeks: 10.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 3 weekly closes (66.7%) in its lower third (≤ ₹4,701.53) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-11-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,538.00 on 2026-12-03, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 120.4% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,538.00 against the base's midpoint ₹4,790.30 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,538.00 against the 10-week average ₹4,584.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.6% from the pivot ₹4,806.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹4,806.10 is 5.0% below the left peak ₹5,056.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 10.9% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-11 | 12.6% | Cup without a handle: the right side ran past the left peak ₹4,378.40 on 2026-04-10 without a pullback of a week | no | rounded, base length |
| 2026-05-08 | 13.9% | Breakout on 2026-07-21 over the pivot ₹4,679.80 on volume -41.8% vs normal; last close ₹4,668.40, -0.2% from the pivot | no | vs market, base length, shakeout, no wedge, breakout volume |
| 2026-08-27 | 18.9% | Handle forming for 18 sessions; pivot ₹5,056.60 is 8.3% above the last close ₹4,668.40 | no | upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
