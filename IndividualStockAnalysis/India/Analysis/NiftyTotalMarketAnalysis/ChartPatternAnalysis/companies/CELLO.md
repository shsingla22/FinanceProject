# CELLO — Cello World Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-25 over the pivot ₹378.10 on volume -70.6% vs normal; last close ₹358.10, -5.3% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume.

![weekly chart](../charts/CELLO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹358.10 | ₹603.90 | ₹314.00 | 40.7% | ₹362.08 | ₹360.31 | 1,089,716 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-07 | ₹398.00 | |
| Cup low | 2026-10-30 | ₹326.00 | 18.1% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹378.10 | 5.0% below the left peak |
| Handle low | 2026-11-06 | ₹350.10 | 7.4% below the pivot |
| Breakout | 2026-11-25 | ₹378.25 | volume 322,659 |
| Last close | 2026-12-07 | ₹358.10 | -5.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 40.9% under the year's high ₹673.80 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.8% from ₹314.00 (2026-10-01) to ₹398.00 (2026-10-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 13.9%, 4.5%, 4.8%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 14.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.1% from the left peak ₹398.00 (2026-10-07) to the low ₹326.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.1% against the Nifty 500's 3.8% over the same weeks: 4.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 5 weekly closes (20.0%) in its lower third (≤ ₹350.00) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.6 months, 2026-10-07 to 2026-11-25 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹350.10 on 2026-11-06, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 12.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹350.10 against the base's midpoint ₹362.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹350.10 against the 10-week average ₹344.58 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.4% from the pivot ₹378.10 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹378.10 is 5.0% below the left peak ₹398.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -70.6% against the 50-day average on 2026-11-25 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹378.25, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-03 | 40.2% | Cup forming — right side not yet recovered: 31.8% below the left peak, 40.2% deep so far | no | clear uptrend, prior uptrend, vs market, base length |
| 2026-04-16 | 23.9% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-08-05 | 13.6% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
