# BPCL — Bharat Petroleum Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-08-03 over the pivot ₹321.90 on volume -27.5% vs normal; last close ₹293.60, -8.8% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, no wedge, breakout volume.

![weekly chart](../charts/BPCL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹293.60 | ₹391.65 | ₹266.60 | 25.0% | ₹297.64 | ₹305.37 | 5,447,858 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-21 | ₹320.10 | |
| Cup low | 2026-05-18 | ₹276.60 | 13.6% below the peak |
| Handle starts (the pivot) | 2026-07-21 | ₹321.90 | -0.6% below the left peak |
| Handle low | 2026-07-23 | ₹305.10 | 5.2% below the pivot |
| Breakout | 2026-08-03 | ₹329.95 | volume 6,348,806 |
| Last close | 2026-12-07 | ₹293.60 | -8.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.3% under the year's high ₹391.65 (2026-02-05) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.1% from ₹266.60 (2026-04-02) to ₹320.10 (2026-04-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 4.5%, 4.8%, 5.3%, 5.1%, 5.4%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 89.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.6% from the left peak ₹320.10 (2026-04-21) to the low ₹276.60 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.6% against the Nifty 500's 3.9% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 5 weekly closes (20.0%) in its lower third (≤ ₹291.10) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-04-21 to 2026-08-03 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-07-21 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹305.10 on 2026-07-23, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 64.0% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹305.10 against the base's midpoint ₹298.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹305.10 against the 10-week average ₹305.07 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.2% from the pivot ₹321.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹321.90 is -0.6% ABOVE the left peak ₹320.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -27.5% against the 50-day average on 2026-08-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹329.95, +2.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-01 | 11.0% | Base failed — the handle broke the cup's low | no | depth, base length, upper half, above 10wk, handle drop |
| 2026-08-03 | 10.3% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-11 | 10.8% | Cup forming — right side not yet recovered: 9.1% below the left peak, 10.8% deep so far | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
