# DEEPAKFERT — Deepak Fertilisers & Petrochemicals Corp. Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-28 over the pivot ₹1,642.00 on volume -31.0% vs normal; last close ₹1,512.00, -7.9% from the pivot — since fallen below the handle's low.** Does not qualify — fails vs market, rounded, base length, shakeout, upper half, breakout volume.

![weekly chart](../charts/DEEPAKFERT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,512.00 | ₹1,681.00 | ₹866.40 | 10.1% | ₹1,330.78 | ₹1,426.92 | 454,874 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-03 | ₹1,680.00 | |
| Cup low | 2026-07-13 | ₹1,475.70 | 12.2% below the peak |
| Handle starts (the pivot) | 2026-07-16 | ₹1,642.00 | 2.3% below the left peak |
| Handle low | 2026-07-27 | ₹1,557.10 | 5.2% below the pivot |
| Breakout | 2026-07-28 | ₹1,647.40 | volume 288,005 |
| Last close | 2026-12-07 | ₹1,512.00 | -7.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.5% under the year's high ₹1,778.60 (2025-07-03); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.9% from ₹866.40 (2026-03-23) to ₹1,680.00 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.6%); ranges 10.4%, 4.7%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 71.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-31) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 12.2% from the left peak ₹1,680.00 (2026-07-03) to the low ₹1,475.70 (2026-07-13) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 12.2% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.2% against the Nifty 500's 2.2% over the same weeks: 5.4x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 3 weekly closes (33.3%) in its lower third (≤ ₹1,543.80) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-07-03 to 2026-07-28 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-07-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,557.10 on 2026-07-27, -0.7% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,557.10 against the base's midpoint ₹1,577.85 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,557.10 against the 10-week average ₹1,549.74 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.2% from the pivot ₹1,642.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,642.00 is 2.3% below the left peak ₹1,680.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -31.0% against the 50-day average on 2026-07-28 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,647.40, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-31 | 34.0% | Cup without a handle: the right side ran past the left peak ₹1,312.80 on 2026-05-08 without a pullback of a week | no | clear uptrend |
| 2026-08-04 | 35.0% | Right side at the high — handle not yet formed | no | vs market, rounded, handle length, shakeout |
| 2026-10-07 | 23.1% | Cup without a handle: the right side ran past the left peak ₹1,421.00 on 2026-11-18 without a pullback of a week | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
