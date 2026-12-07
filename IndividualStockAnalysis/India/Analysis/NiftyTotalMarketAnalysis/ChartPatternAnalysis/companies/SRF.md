# SRF — SRF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-16 over the pivot ₹2,859.50 on volume +162.4% vs normal; last close ₹2,622.60, -8.3% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, prior uptrend, shakeout, upper half, above 10wk.

![weekly chart](../charts/SRF.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,622.60 | ₹3,143.00 | ₹2,178.30 | 16.6% | ₹2,488.19 | ₹2,593.64 | 308,459 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-03 | ₹3,081.70 | |
| Cup low | 2026-04-06 | ₹2,355.00 | 23.6% below the peak |
| Handle starts (the pivot) | 2026-07-06 | ₹2,859.50 | 7.2% below the left peak |
| Handle low | 2026-07-08 | ₹2,691.60 | 5.9% below the pivot |
| Breakout | 2026-07-16 | ₹2,889.30 | volume 1,592,675 |
| Last close | 2026-12-07 | ₹2,622.60 | -8.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.3% under the year's high ₹3,325.00 (2025-07-10); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.5% from ₹2,557.75 (2025-01-29) to ₹3,081.70 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 5.3%, 4.9%, 2.9%, 6.6%, 6.1%, 7.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 53.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-05-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.6% from the left peak ₹3,081.70 (2026-02-03) to the low ₹2,355.00 (2026-04-06) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.6% against the Nifty 500's 13.7% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 14 weekly closes (64.3%) in its lower third (≤ ₹2,597.23) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 5.4 months, 2026-02-03 to 2026-07-16 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-07-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,691.60 on 2026-07-08, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,691.60 against the base's midpoint ₹2,718.35 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,691.60 against the 10-week average ₹2,722.01 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.9% from the pivot ₹2,859.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,859.50 is 7.2% below the left peak ₹3,081.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +162.4% against the 50-day average on 2026-07-16 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹2,889.30, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-17 | 13.6% | Base failed — the handle broke the cup's low | no | vs market, upper half, above 10wk, handle drop |
| 2025-12-26 | 15.8% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-07-21 | 26.7% | Right side at the high — handle not yet formed | no | clear uptrend, prior uptrend, vs market, rounded, handle length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
