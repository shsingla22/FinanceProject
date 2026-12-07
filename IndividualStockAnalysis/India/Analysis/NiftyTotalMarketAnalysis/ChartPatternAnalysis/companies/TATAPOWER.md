# TATAPOWER — Tata Power Co. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-02-11 over the pivot ₹372.25 on volume -15.6% vs normal; last close ₹329.00, -11.6% from the pivot — since fallen below the handle's low.** Does not qualify — fails prior uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/TATAPOWER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹329.00 | ₹464.90 | ₹319.10 | 29.2% | ₹340.23 | ₹367.62 | 6,524,891 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-01-02 | ₹393.65 | |
| Cup low | 2026-01-27 | ₹342.50 | 13.0% below the peak |
| Handle starts (the pivot) | 2026-02-04 | ₹372.25 | 5.4% below the left peak |
| Handle low | 2026-02-05 | ₹360.70 | 3.1% below the pivot |
| Breakout | 2026-02-11 | ₹375.65 | volume 3,660,476 |
| Last close | 2026-12-07 | ₹329.00 | -11.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.6% under the year's high ₹416.80 (2025-06-11); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.6% from ₹326.35 (2025-02-17) to ₹393.65 (2026-01-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 8.3%, 6.5%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-23) traded 87.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 13.0% from the left peak ₹393.65 (2026-01-02) to the low ₹342.50 (2026-01-27) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 13.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.0% against the Nifty 500's 5.8% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹359.55) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-01-02 to 2026-02-11 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-02-04 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹360.70 on 2026-02-05, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 72.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹360.70 against the base's midpoint ₹368.07 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹360.70 against the 10-week average ₹371.47 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.1% from the pivot ₹372.25 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹372.25 is 5.4% below the left peak ₹393.65 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -15.6% against the 50-day average on 2026-02-11 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹375.65, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-30 | 10.5% | Base failed — the handle broke the cup's low | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-04-28 | 15.9% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-08-14 | 11.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-11 | 13.8% | Cup forming — right side not yet recovered: 11.1% below the left peak, 13.8% deep so far | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
