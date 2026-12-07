# LICHSGFIN — LIC Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-09-03 over the pivot ₹543.40 on volume +185.6% vs normal; last close ₹612.55, +12.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk.

![weekly chart](../charts/LICHSGFIN.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹612.55 | ₹625.80 | ₹458.90 | 2.1% | ₹560.56 | ₹546.20 | 3,584,785 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-15 | ₹570.75 | |
| Cup low | 2026-08-24 | ₹485.45 | 14.9% below the peak |
| Handle starts (the pivot) | 2026-08-27 | ₹543.40 | 4.8% below the left peak |
| Handle low | 2026-09-02 | ₹525.25 | 3.3% below the pivot |
| Breakout | 2026-09-03 | ₹554.00 | volume 6,011,488 |
| Last close | 2026-12-07 | ₹612.55 | +12.7% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.7% under the year's high ₹646.50 (2025-07-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 24.4% from ₹458.90 (2026-03-23) to ₹570.75 (2026-06-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 10.8%, 9.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 72.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-09-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.9% from the left peak ₹570.75 (2026-06-15) to the low ₹485.45 (2026-08-24) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.9% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.9% against the Nifty 500's 2.2% over the same weeks: 6.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹513.88) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.6 months, 2026-06-15 to 2026-09-03 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-08-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹525.25 on 2026-09-02, -0.4% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 172.8% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹525.25 against the base's midpoint ₹528.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹525.25 against the 10-week average ₹529.23 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 3.3% from the pivot ₹543.40 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹543.40 is 4.8% below the left peak ₹570.75 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +185.6% against the 50-day average on 2026-09-03 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹554.00, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-19 | 18.1% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-02-25 | 11.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, upper half, above 10wk |
| 2026-05-11 | 12.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk |
| 2026-09-04 | 14.2% | Base failed — the handle broke the cup's low | no | prior uptrend, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
