# VTL — Vardhman Textiles Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, handle length, upper half, above 10wk.

![weekly chart](../charts/VTL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹528.50 | ₹688.00 | ₹391.00 | 23.2% | ₹520.58 | ₹576.75 | 357,273 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-01 | ₹637.85 | |
| Cup low | 2026-09-16 | ₹543.35 | 14.8% below the peak |
| Handle starts (the pivot) | 2026-09-24 | ₹596.60 | 6.5% below the left peak |
| Handle low | 2026-09-28 | ₹538.60 | 9.7% below the pivot |
| Last close | 2026-12-07 | ₹528.50 | -11.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.3% under the year's high ₹688.00 (2026-07-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹385.50 (2025-10-14) to ₹637.85 (2026-09-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.6%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 12.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.8% from the left peak ₹637.85 (2026-09-01) to the low ₹543.35 (2026-09-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.8% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.8% against the Nifty 500's 3.7% over the same weeks: 4.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹574.85) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-09-01 to 2026-09-28 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-09-24 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹538.60 on 2026-09-28, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 18.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹538.60 against the base's midpoint ₹590.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹538.60 against the 10-week average ₹581.58 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.7% from the pivot ₹596.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹596.60 is 6.5% below the left peak ₹637.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-19 | 16.6% | Cup without a handle: the right side ran past the left peak ₹468.95 on 2026-02-03 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-05-06 | 13.1% | Cup without a handle: the right side ran past the left peak ₹647.00 on 2026-06-19 without a pullback of a week | no | vs market, rounded, base length |
| 2026-07-06 | 17.6% | Base failed — the handle broke the cup's low | no | vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
