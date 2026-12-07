# AVALON — Avalon Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Base failed — the handle broke the cup's low.** Does not qualify — fails vs market, rounded, base length, handle length, upper half.

![weekly chart](../charts/AVALON.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,046.10 | ₹2,618.00 | ₹777.30 | 21.8% | ₹1,977.99 | ₹1,944.07 | 512,521 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-18 | ₹2,618.00 | |
| Cup low | 2026-09-24 | ₹2,280.00 | 12.9% below the peak |
| Handle starts (the pivot) | 2026-09-25 | ₹2,458.00 | 6.1% below the left peak |
| Handle low | 2026-09-29 | ₹2,240.00 | 8.9% below the pivot |
| Last close | 2026-12-07 | ₹2,046.10 | -16.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 236.8% from ₹777.30 (2026-01-29) to ₹2,618.00 (2026-09-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.0%; the stock's usual weekly range 10.1%); ranges 12.2%, 8.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 60.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.9% from the left peak ₹2,618.00 (2026-09-18) to the low ₹2,280.00 (2026-09-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.9% against the Nifty 500's 1.7% over the same weeks: 7.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹2,392.67) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.4 months, 2026-09-18 to 2026-09-29 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 3 sessions (0.6 weeks) from 2026-09-25 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹2,240.00 on 2026-09-29, made in its first days — no later undercut | — n/a |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 23.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,240.00 against the base's midpoint ₹2,449.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,240.00 against the 10-week average ₹2,175.88 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | too short to judge | — n/a |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.9% from the pivot ₹2,458.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,458.00 is 6.1% below the left peak ₹2,618.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-08 | 10.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-02-06 | 15.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-07-02 | 12.5% | Cup without a handle: the right side ran past the left peak ₹1,853.00 on 2026-08-07 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
