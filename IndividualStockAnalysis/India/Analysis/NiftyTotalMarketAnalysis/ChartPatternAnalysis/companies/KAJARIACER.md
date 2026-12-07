# KAJARIACER — Kajaria Ceramics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-13 over the pivot ₹1,232.90 on volume +124.4% vs normal; last close ₹1,203.00, -2.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, shakeout.

![weekly chart](../charts/KAJARIACER.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,203.00 | ₹1,275.00 | ₹869.60 | 5.7% | ₹1,190.48 | ₹1,186.64 | 524,751 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-28 | ₹1,246.80 | |
| Cup low | 2026-05-18 | ₹1,041.20 | 16.5% below the peak |
| Handle starts (the pivot) | 2026-06-25 | ₹1,232.90 | 1.1% below the left peak |
| Handle low | 2026-06-29 | ₹1,168.20 | 5.2% below the pivot |
| Breakout | 2026-07-13 | ₹1,236.40 | volume 752,065 |
| Last close | 2026-12-07 | ₹1,203.00 | -2.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.7% under the year's high ₹1,321.90 (2025-08-08); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.0% from ₹764.80 (2025-05-07) to ₹1,246.80 (2026-04-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 6.9%, 6.7%, 5.3%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 33.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.5% from the left peak ₹1,246.80 (2026-04-28) to the low ₹1,041.20 (2026-05-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.5% against the Nifty 500's 3.9% over the same weeks: 4.2x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 8 weekly closes (75.0%) in its lower third (≤ ₹1,109.73) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-04-28 to 2026-07-13 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-06-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,168.20 on 2026-06-29, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,168.20 against the base's midpoint ₹1,144.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,168.20 against the 10-week average ₹1,122.70 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.2% from the pivot ₹1,232.90 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,232.90 is 1.1% below the left peak ₹1,246.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +124.4% against the 50-day average on 2026-07-13 | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹1,236.40, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-17 | 32.8% | Handle stalled — no breakout in twelve weeks | no | vs market, base length, handle length, above 10wk |
| 2026-02-18 | 13.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-08-14 | 14.7% | Right side at the high — handle not yet formed | no | rounded, handle length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
