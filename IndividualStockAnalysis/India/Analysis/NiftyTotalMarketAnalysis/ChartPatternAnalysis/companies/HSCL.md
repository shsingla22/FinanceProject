# HSCL — Himadri Speciality Chemical Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-16 over the pivot ₹693.90 on volume +128.8% vs normal; last close ₹564.00, -18.7% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge.

![weekly chart](../charts/HSCL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹564.00 | ₹819.50 | ₹421.00 | 31.2% | ₹567.21 | ₹647.32 | 1,867,036 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-18 | ₹718.00 | |
| Cup low | 2026-06-24 | ₹630.05 | 12.2% below the peak |
| Handle starts (the pivot) | 2026-07-06 | ₹693.90 | 3.4% below the left peak |
| Handle low | 2026-07-08 | ₹635.85 | 8.4% below the pivot |
| Breakout | 2026-07-16 | ₹722.35 | volume 29,546,420 |
| Last close | 2026-12-07 | ₹564.00 | -18.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 71.6% from ₹418.50 (2025-11-24) to ₹718.00 (2026-06-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 8.2%, 7.8%, 8.8%, 12.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 80.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.2% from the left peak ₹718.00 (2026-06-18) to the low ₹630.05 (2026-06-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% against the Nifty 500's 1.1% over the same weeks: 11.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 2 weekly closes (0.0%) in its lower third (≤ ₹659.37) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-06-18 to 2026-07-16 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-07-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹635.85 on 2026-07-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹635.85 against the base's midpoint ₹674.02 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹635.85 against the 10-week average ₹646.35 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.4% from the pivot ₹693.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹693.90 is 3.4% below the left peak ₹718.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +128.8% against the 50-day average on 2026-07-16 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹722.35, +4.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 12.0% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, rounded, base length, upper half, above 10wk, handle drop |
| 2026-02-23 | 15.4% | Cup without a handle: the right side ran past the left peak ₹497.35 on 2026-04-21 without a pullback of a week | no | clear uptrend, rounded, base length |
| 2026-05-06 | 11.3% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half, handle drop |
| 2026-07-21 | 10.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |
| 2026-08-14 | 39.1% | Cup forming — right side not yet recovered: 29.0% below the left peak, 39.1% deep so far | no | vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
