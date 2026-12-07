# ORKLAINDIA — Orkla India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 22 sessions; pivot ₹586.00 is 11.9% above the last close ₹523.90.** Does not qualify — fails clear uptrend, prior uptrend, rounded, upper half, above 10wk.

![weekly chart](../charts/ORKLAINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹523.90 | ₹659.95 | ₹503.50 | 20.6% | ₹542.44 | ₹572.78 | 70,653 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-28 | ₹616.45 | |
| Cup low | 2026-10-26 | ₹503.50 | 18.3% below the peak |
| Handle starts (the pivot) | 2026-11-05 | ₹586.00 | 4.9% below the left peak |
| Handle low | 2026-11-23 | ₹521.00 | 11.1% below the pivot |
| Last close | 2026-12-07 | ₹523.90 | -10.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.9% under the year's high ₹760.00 (2025-11-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.6% from ₹533.25 (2026-02-17) to ₹616.45 (2026-08-28) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 12.3%, 3.4%, 5.7%, 6.0%, 4.8%, 2.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 45.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.3% from the left peak ₹616.45 (2026-08-28) to the low ₹503.50 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.3% against the Nifty 500's 8.9% over the same weeks: 2.1x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 3 of the cup's 11 weekly closes (27.3%) in its lower third (≤ ₹541.15) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.3 months, 2026-08-28 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹521.00 on 2026-11-23, 3.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 24.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹521.00 against the base's midpoint ₹559.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹521.00 against the 10-week average ₹545.39 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 11.1% from the pivot ₹586.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹586.00 is 4.9% below the left peak ₹616.45 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-02 | 14.9% | Base failed — the handle broke the cup's low | no | rounded, base length, handle length, upper half, above 10wk |
| 2026-03-06 | 12.4% | Cup without a handle: the right side ran past the left peak ₹611.25 on 2026-04-10 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-04-23 | 18.0% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-11-05 | 11.1% | Cup forming — right side not yet recovered: 10.6% below the left peak, 11.1% deep so far | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
