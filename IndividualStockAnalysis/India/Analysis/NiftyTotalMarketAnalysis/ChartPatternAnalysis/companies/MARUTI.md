# MARUTI — Maruti Suzuki India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-19 over the pivot ₹13,215.00 on volume +195.0% vs normal; last close ₹13,591.00, +2.8% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, shakeout, upper half.

![weekly chart](../charts/MARUTI.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹13,591.00 | ₹17,370.00 | ₹10,985.00 | 21.8% | ₹12,609.30 | ₹13,030.73 | 593,826 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-07 | ₹14,598.00 | |
| Cup low | 2026-10-22 | ₹10,985.00 | 24.7% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹13,215.00 | 9.5% below the left peak |
| Handle low | 2026-11-16 | ₹12,535.00 | 5.1% below the pivot |
| Breakout | 2026-11-19 | ₹13,589.00 | volume 1,512,428 |
| Last close | 2026-12-07 | ₹13,591.00 | +2.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.0% under the year's high ₹17,370.00 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.6% from ₹12,201.00 (2026-03-30) to ₹14,598.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.4%; the stock's usual weekly range 4.1%); ranges 10.5%, 4.3%, 10.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 75.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.7% from the left peak ₹14,598.00 (2026-07-07) to the low ₹10,985.00 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.7% against the Nifty 500's 9.2% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 18 weekly closes (38.9%) in its lower third (≤ ₹12,189.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.4 months, 2026-07-07 to 2026-11-19 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹12,535.00 on 2026-11-16, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 107.5% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹12,535.00 against the base's midpoint ₹12,791.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹12,535.00 against the 10-week average ₹11,933.00 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.1% from the pivot ₹13,215.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹13,215.00 is 9.5% below the left peak ₹14,598.00 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +195.0% against the 50-day average on 2026-11-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹13,589.00, +2.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 36.8% | Cup forming — right side not yet recovered: 21.8% below the left peak, 36.8% deep so far | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
