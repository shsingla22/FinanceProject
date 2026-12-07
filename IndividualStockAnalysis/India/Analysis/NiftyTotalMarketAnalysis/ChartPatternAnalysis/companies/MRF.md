# MRF — MRF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹133,960.00 is 4.0% above the last close ₹128,815.00.** Does not qualify — fails clear uptrend, prior uptrend, rounded, shakeout.

![weekly chart](../charts/MRF.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹128,815.00 | ₹155,695.00 | ₹115,190.00 | 17.3% | ₹125,072.00 | ₹127,850.67 | 4,315 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-07 | ₹138,990.00 | |
| Cup low | 2026-10-29 | ₹115,190.00 | 17.1% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹133,960.00 | 3.6% below the left peak |
| Handle low | 2026-12-07 | ₹128,360.00 | 4.2% below the pivot |
| Last close | 2026-12-07 | ₹128,815.00 | -3.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.0% under the year's high ₹163,600.00 (2025-10-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.9% from ₹122,000.00 (2026-05-29) to ₹138,990.00 (2026-07-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 9.9%, 4.2%, 2.8%, 3.0%, 4.4%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹138,990.00 (2026-07-07) to the low ₹115,190.00 (2026-10-29) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 10.0% over the same weeks: 1.7x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 18 weekly closes (22.2%) in its lower third (≤ ₹123,123.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.0 months, 2026-07-07 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹128,360.00 on 2026-12-07, 0.4% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 86.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹128,360.00 against the base's midpoint ₹127,090.00 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹128,360.00 against the 10-week average ₹125,072.00 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.2% from the pivot ₹133,960.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹133,960.00 is 3.6% below the left peak ₹138,990.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-24 | 20.5% | Base failed — the handle broke the cup's low | no | vs market, rounded, upper half, above 10wk, handle drop |
| 2026-02-11 | 19.0% | Base failed — the handle broke the cup's low | no | rounded, upper half, above 10wk, handle drop |
| 2026-04-16 | 13.3% | Breakout on 2026-07-03 over the pivot ₹132,885.00 on volume +111.9% vs normal; last close ₹128,815.00, -3.1% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
