# WELSPUNLIV — Welspun Living Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails depth, vs market, rounded, base length, handle length, upper half.

![weekly chart](../charts/WELSPUNLIV.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹284.95 | ₹293.90 | ₹107.10 | 3.0% | ₹249.78 | ₹200.27 | 8,014,616 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-07 | ₹245.50 | |
| Cup low | 2026-10-09 | ₹220.01 | 10.4% below the peak |
| Handle starts (the pivot) | 2026-10-14 | ₹234.47 | 4.5% below the left peak |
| Handle low | 2026-10-15 | ₹216.10 | 7.8% below the pivot |
| Last close | 2026-12-07 | ₹284.95 | +21.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 129.2% from ₹107.10 (2026-03-30) to ₹245.50 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 8.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 74.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 10.4% from the left peak ₹245.50 (2026-10-07) to the low ₹220.01 (2026-10-09) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 10.4% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.4% against the Nifty 500's 2.0% over the same weeks: 5.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 2 weekly closes (100.0%) in its lower third (≤ ₹228.51) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.3 months, 2026-10-07 to 2026-10-15 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 2 sessions (0.4 weeks) from 2026-10-14 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹216.10 on 2026-10-15, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 30.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹216.10 against the base's midpoint ₹232.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹216.10 against the 10-week average ₹207.90 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹234.47 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹234.47 is 4.5% below the left peak ₹245.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-28 | 15.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-02-04 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half |
| 2026-07-13 | 12.6% | Cup without a handle: the right side ran past the left peak ₹174.97 on 2026-08-18 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
