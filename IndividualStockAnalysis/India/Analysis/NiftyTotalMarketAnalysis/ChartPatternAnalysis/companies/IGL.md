# IGL — Indraprastha Gas Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹155.95 is 6.7% above the last close ₹146.11.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk.

![weekly chart](../charts/IGL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹146.11 | ₹200.99 | ₹125.63 | 27.3% | ₹144.97 | ₹151.31 | 1,747,011 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-17 | ₹175.60 | |
| Cup low | 2026-11-02 | ₹125.63 | 28.5% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹155.95 | 11.2% below the left peak |
| Handle low | 2026-12-07 | ₹144.45 | 7.4% below the pivot |
| Last close | 2026-12-07 | ₹146.11 | -6.3% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.3% under the year's high ₹229.00 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 23.9% from ₹141.74 (2026-04-02) to ₹175.60 (2026-06-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 9.6%, 6.1%, 6.6%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 61.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.5% from the left peak ₹175.60 (2026-06-17) to the low ₹125.63 (2026-11-02) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.5% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 23 weekly closes (8.7%) in its lower third (≤ ₹142.29) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 5.7 months, 2026-06-17 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹144.45 on 2026-12-07, 2.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 54.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹144.45 against the base's midpoint ₹150.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹144.45 against the 10-week average ₹144.97 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.4% from the pivot ₹155.95 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹155.95 is 11.2% below the left peak ₹175.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-30 | 28.8% | Handle stalled — no breakout in twelve weeks | no | clear uptrend, prior uptrend, rounded, base length, handle length, upper half, above 10wk, handle drop |
| 2026-04-23 | 13.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
