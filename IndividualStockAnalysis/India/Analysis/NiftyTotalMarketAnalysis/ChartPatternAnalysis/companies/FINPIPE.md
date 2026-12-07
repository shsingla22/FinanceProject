# FINPIPE — Finolex Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹151.65 is 5.8% above the last close ₹143.39.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/FINPIPE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹143.39 | ₹200.40 | ₹137.00 | 28.4% | ₹145.25 | ₹158.69 | 492,562 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-10-15 | ₹159.84 | |
| Cup low | 2026-10-30 | ₹137.00 | 14.3% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹151.65 | 5.1% below the left peak |
| Handle low | 2026-12-04 | ₹139.83 | 7.8% below the pivot |
| Last close | 2026-12-07 | ₹143.39 | -5.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.2% under the year's high ₹200.40 (2026-05-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.3% from ₹147.54 (2026-03-30) to ₹159.84 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.3%; the stock's usual weekly range 5.5%); ranges 5.7%, 5.1%, 6.0%, 5.5%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 66.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.3% from the left peak ₹159.84 (2026-10-15) to the low ₹137.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 3.8% over the same weeks: 3.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹144.61) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹139.83 on 2026-12-04, 4.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹139.83 against the base's midpoint ₹148.42 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹139.83 against the 10-week average ₹145.96 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.8% from the pivot ₹151.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹151.65 is 5.1% below the left peak ₹159.84 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-09-15 | 27.1% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| 2025-11-10 | 16.7% | Breakout on 2026-02-12 over the pivot ₹185.10 on volume +1889.4% vs normal; last close ₹143.39, -22.5% from the pivot — since fallen below the handle's low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk |
| 2026-02-12 | 12.2% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-27 | 16.2% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, base length, upper half, above 10wk |
| 2026-06-23 | 26.6% | Cup forming — right side not yet recovered: 23.2% below the left peak, 26.6% deep so far | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
