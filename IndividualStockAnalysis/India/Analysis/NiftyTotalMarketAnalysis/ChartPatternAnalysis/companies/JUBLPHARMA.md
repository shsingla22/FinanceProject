# JUBLPHARMA — Jubilant Pharmova Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-12-07 over the pivot ₹1,001.00 on volume +21.6% vs normal; last close ₹1,015.55, +1.5% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume.

![weekly chart](../charts/JUBLPHARMA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,015.55 | ₹1,118.50 | ₹786.05 | 9.2% | ₹948.80 | ₹962.47 | 222,501 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-21 | ₹1,091.85 | |
| Cup low | 2026-10-23 | ₹895.10 | 18.0% below the peak |
| Handle starts (the pivot) | 2026-11-16 | ₹1,001.00 | 8.3% below the left peak |
| Handle low | 2026-11-25 | ₹911.35 | 9.0% below the pivot |
| Breakout | 2026-12-07 | ₹1,015.55 | volume 267,538 |
| Last close | 2026-12-07 | ₹1,015.55 | +1.5% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹1,184.80 (2025-10-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.9% from ₹786.05 (2026-03-09) to ₹1,091.85 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.8%, 9.3%, 3.9%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 29.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.0% from the left peak ₹1,091.85 (2026-09-21) to the low ₹895.10 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 6.6% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 8 weekly closes (62.5%) in its lower third (≤ ₹960.68) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 14 sessions (2.8 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹911.35 on 2026-11-25, 1.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 27.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹911.35 against the base's midpoint ₹993.47 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹911.35 against the 10-week average ₹956.23 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.0% from the pivot ₹1,001.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,001.00 is 8.3% below the left peak ₹1,091.85 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +21.6% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,015.55, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 29.0% | Breakout on 2026-09-18 over the pivot ₹1,042.00 on volume +7.2% vs normal; last close ₹1,015.55, -2.5% from the pivot | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop, breakout volume |
| 2026-07-16 | 18.6% | Cup without a handle: the right side ran past the left peak ₹1,042.00 on 2026-09-18 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
