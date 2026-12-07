# TATACONSUM — Tata Consumer Products Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,185.80 is 4.3% above the last close ₹1,137.40.** Does not qualify — fails prior uptrend, vs market, rounded, base length.

![weekly chart](../charts/TATACONSUM.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,137.40 | ₹1,282.70 | ₹916.00 | 11.3% | ₹1,064.88 | ₹1,072.35 | 1,681,423 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-12 | ₹1,282.70 | |
| Cup low | 2026-10-26 | ₹916.00 | 28.6% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹1,185.80 | 7.6% below the left peak |
| Handle low | 2026-12-02 | ₹1,108.20 | 6.5% below the pivot |
| Last close | 2026-12-07 | ₹1,137.40 | -4.1% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.4% from ₹1,007.20 (2026-04-02) to ₹1,282.70 (2026-05-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 7.2%, 4.6%, 5.0%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 41.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 28.6% from the left peak ₹1,282.70 (2026-05-12) to the low ₹916.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 28.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.6% against the Nifty 500's 10.0% over the same weeks: 2.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 9 of the cup's 28 weekly closes (32.1%) in its lower third (≤ ₹1,038.23) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 6.9 months, 2026-05-12 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,108.20 on 2026-12-02, 3.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,108.20 against the base's midpoint ₹1,099.35 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,108.20 against the 10-week average ₹1,046.26 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.5% from the pivot ₹1,185.80 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,185.80 is 7.6% below the left peak ₹1,282.70 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-07 | 11.8% | Base failed — the handle broke the cup's low | no | depth, rounded, base length, upper half, above 10wk |
| 2026-02-25 | 15.0% | Breakout on 2026-05-11 over the pivot ₹1,197.00 on volume +1195.3% vs normal; last close ₹1,137.40, -5.0% from the pivot | no | prior uptrend, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
