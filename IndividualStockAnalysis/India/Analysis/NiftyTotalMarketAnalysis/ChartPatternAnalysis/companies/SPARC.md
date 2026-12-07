# SPARC — Sun Pharma Advanced Research Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-06-12 over the pivot ₹222.59 on volume +17.5% vs normal; last close ₹182.05, -18.2% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume.

![weekly chart](../charts/SPARC.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹182.05 | ₹289.00 | ₹108.00 | 37.0% | ₹186.45 | ₹205.19 | 1,572,934 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-26 | ₹248.75 | |
| Cup low | 2026-06-02 | ₹194.10 | 22.0% below the peak |
| Handle starts (the pivot) | 2026-06-05 | ₹222.59 | 10.5% below the left peak |
| Handle low | 2026-06-08 | ₹201.10 | 9.7% below the pivot |
| Breakout | 2026-06-12 | ₹223.76 | volume 8,477,282 |
| Last close | 2026-12-07 | ₹182.05 | -18.2% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 130.3% from ₹108.00 (2026-03-23) to ₹248.75 (2026-05-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 13.4%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 36.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.0% from the left peak ₹248.75 (2026-05-26) to the low ₹194.10 (2026-06-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.0% against the Nifty 500's 2.3% over the same weeks: 9.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 2 weekly closes (50.0%) in its lower third (≤ ₹212.32) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.6 months, 2026-05-26 to 2026-06-12 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-06-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹201.10 on 2026-06-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 31.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹201.10 against the base's midpoint ₹221.43 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹201.10 against the 10-week average ₹175.37 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.7% from the pivot ₹222.59 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹222.59 is 10.5% below the left peak ₹248.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +17.5% against the 50-day average on 2026-06-12 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹223.76, +0.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-06-02 | 47.2% | Cup without a handle: the right side ran past the left peak ₹204.40 on 2026-05-22 without a pullback of a week | no | clear uptrend, vs market, base length |
| 2026-02-03 | 27.2% | Breakout on 2026-04-08 over the pivot ₹133.70 on volume +82.0% vs normal; last close ₹182.05, +36.2% from the pivot | no | clear uptrend, rounded, base length, shakeout, upper half, above 10wk, no wedge, handle drop |
| 2026-09-25 | 10.8% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-11-09 | 18.4% | Cup forming — right side not yet recovered: 17.1% below the left peak, 18.4% deep so far | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
