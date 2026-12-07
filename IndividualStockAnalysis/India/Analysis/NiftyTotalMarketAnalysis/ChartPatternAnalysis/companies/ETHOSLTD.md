# ETHOSLTD — Ethos Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-13 over the pivot ₹2,555.60 on volume +218.5% vs normal; last close ₹2,778.20, +8.7% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half.

![weekly chart](../charts/ETHOSLTD.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,778.20 | ₹3,217.70 | ₹1,919.40 | 13.7% | ₹2,672.43 | ₹2,609.45 | 51,179 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-23 | ₹2,846.00 | |
| Cup low | 2026-05-18 | ₹2,220.00 | 22.0% below the peak |
| Handle starts (the pivot) | 2026-07-06 | ₹2,555.60 | 10.2% below the left peak |
| Handle low | 2026-07-08 | ₹2,427.00 | 5.0% below the pivot |
| Breakout | 2026-07-13 | ₹2,649.00 | volume 129,401 |
| Last close | 2026-12-07 | ₹2,778.20 | +8.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹3,245.90 (2025-11-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.3% from ₹1,919.40 (2026-03-16) to ₹2,846.00 (2026-04-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.9%; the stock's usual weekly range 8.1%); ranges 6.8%, 5.3%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 16.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-10) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.0% from the left peak ₹2,846.00 (2026-04-23) to the low ₹2,220.00 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.0% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.0% against the Nifty 500's 3.9% over the same weeks: 5.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 8 of the cup's 10 weekly closes (80.0%) in its lower third (≤ ₹2,428.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-04-23 to 2026-07-13 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-07-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,427.00 on 2026-07-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 45.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,427.00 against the base's midpoint ₹2,533.00 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,427.00 against the 10-week average ₹2,403.54 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.0% from the pivot ₹2,555.60 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,555.60 is 10.2% below the left peak ₹2,846.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +218.5% against the 50-day average on 2026-07-13 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹2,649.00, +3.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-05 | 29.8% | Breakout on 2026-04-22 over the pivot ₹2,547.80 on volume +980.5% vs normal; last close ₹2,778.20, +9.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half |
| 2026-08-03 | 13.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
