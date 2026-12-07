# HBLENGINE — HBL Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-10-16 over the pivot ₹829.90 on volume +2154.0% vs normal; last close ₹735.55, -11.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, upper half, above 10wk, handle drop.

![weekly chart](../charts/HBLENGINE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹735.55 | ₹984.90 | ₹613.00 | 25.3% | ₹770.79 | ₹760.15 | 2,244,072 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-25 | ₹844.90 | |
| Cup low | 2026-09-02 | ₹648.00 | 23.3% below the peak |
| Handle starts (the pivot) | 2026-09-28 | ₹829.90 | 1.8% below the left peak |
| Handle low | 2026-10-13 | ₹701.00 | 15.5% below the pivot |
| Breakout | 2026-10-16 | ₹833.15 | volume 41,682,192 |
| Last close | 2026-12-07 | ₹735.55 | -11.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.7% under the year's high ₹1,122.00 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 53.2% from ₹551.60 (2025-07-29) to ₹844.90 (2026-06-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 11.4%, 10.0%, 8.1%, 9.0%, 10.0%, 16.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 45.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-11, 2026-09-18, 2026-10-16); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.3% from the left peak ₹844.90 (2026-06-25) to the low ₹648.00 (2026-09-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.3% against the Nifty 500's 2.4% over the same weeks: 9.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 12 weekly closes (41.7%) in its lower third (≤ ₹713.63) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-06-25 to 2026-10-16 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-09-28 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹701.00 on 2026-10-13, 9.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹701.00 against the base's midpoint ₹746.45 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹701.00 against the 10-week average ₹725.02 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 15.5% from the pivot ₹829.90 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹829.90 is 1.8% below the left peak ₹844.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +2154.0% against the 50-day average on 2026-10-16 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹833.15, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-05 | 37.8% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop |
| 2026-05-07 | 15.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-11-05 | 10.5% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
