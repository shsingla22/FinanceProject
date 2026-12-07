# IDEA — Vodafone Idea Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-25 over the pivot ₹14.31 on volume +298.6% vs normal; last close ₹12.03, -15.9% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half.

![weekly chart](../charts/IDEA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12.03 | ₹15.79 | ₹8.13 | 23.8% | ₹12.18 | ₹13.43 | 368,191,329 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-15 | ₹15.34 | |
| Cup low | 2026-08-07 | ₹12.60 | 17.9% below the peak |
| Handle starts (the pivot) | 2026-08-18 | ₹14.31 | 6.7% below the left peak |
| Handle low | 2026-08-19 | ₹13.88 | 3.0% below the pivot |
| Breakout | 2026-08-25 | ₹15.19 | volume 1,590,234,933 |
| Last close | 2026-12-07 | ₹12.03 | -15.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 150.7% from ₹6.12 (2025-08-14) to ₹15.34 (2026-06-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 10.1%, 5.8%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-07) traded 62.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.9% from the left peak ₹15.34 (2026-06-15) to the low ₹12.60 (2026-08-07) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.9% against the Nifty 500's 2.2% over the same weeks: 8.0x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 9 weekly closes (33.3%) in its lower third (≤ ₹13.51) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.3 months, 2026-06-15 to 2026-08-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-08-18 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹13.88 on 2026-08-19, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹13.88 against the base's midpoint ₹13.97 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹13.88 against the 10-week average ₹13.82 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.0% from the pivot ₹14.31 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹14.31 is 6.7% below the left peak ₹15.34 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +298.6% against the 50-day average on 2026-08-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹15.19, +6.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-14 | 12.0% | Cup without a handle: the right side ran past the left peak ₹11.08 on 2025-12-12 without a pullback of a week | no | vs market, rounded, base length |
| 2025-12-31 | 15.3% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-02-11 | 31.7% | Cup without a handle: the right side ran past the left peak ₹11.90 on 2026-05-11 without a pullback of a week | no | — |
| 2026-11-12 | 12.5% | Cup forming — right side not yet recovered: 8.5% below the left peak, 12.5% deep so far | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
