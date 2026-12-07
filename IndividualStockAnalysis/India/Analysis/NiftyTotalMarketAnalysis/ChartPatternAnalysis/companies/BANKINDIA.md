# BANKINDIA — Bank of India

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Right side at the high — handle not yet formed.** Does not qualify — fails vs market, base length, handle length.

![weekly chart](../charts/BANKINDIA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹175.29 | ₹178.36 | ₹123.64 | 1.7% | ₹149.46 | ₹144.46 | 11,195,444 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-27 | ₹178.36 | |
| Cup low | 2026-10-26 | ₹123.64 | 30.7% below the peak |
| Handle starts (the pivot) | 2026-12-07 | ₹175.33 | 1.7% below the left peak |
| Last close | 2026-12-07 | ₹175.29 | -0.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 92.5% from ₹92.66 (2025-03-11) to ₹178.36 (2026-02-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 8.7%, 6.6%, 6.1%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 32.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 30.7% from the left peak ₹178.36 (2026-02-27) to the low ₹123.64 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 30.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.7% against the Nifty 500's 11.4% over the same weeks: 2.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 16 of the cup's 39 weekly closes (41.0%) in its lower third (≤ ₹141.88) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 9.3 months, 2026-02-27 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 1 sessions (0.2 weeks) from 2026-12-07 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹175.33 is 1.7% below the left peak ₹178.36 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-04-22 | 11.4% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| 2026-06-15 | 11.3% | Base failed — the handle broke the cup's low | no | clear uptrend, depth, vs market, rounded, handle length, upper half, above 10wk, handle drop |
| 2026-07-21 | 15.1% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, handle length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
