# WHIRLPOOL — Whirlpool of India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 49 sessions; pivot ₹960.00 is 17.0% above the last close ₹820.25.** Does not qualify — fails clear uptrend, vs market, base length, handle length, upper half, above 10wk, handle drop.

![weekly chart](../charts/WHIRLPOOL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹820.25 | ₹1,072.00 | ₹706.00 | 23.5% | ₹817.38 | ₹806.99 | 1,397,157 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-28 | ₹1,029.95 | |
| Cup low | 2026-09-18 | ₹706.00 | 31.5% below the peak |
| Handle starts (the pivot) | 2026-09-25 | ₹960.00 | 6.8% below the left peak |
| Handle low | 2026-10-26 | ₹774.05 | 19.4% below the pivot |
| Last close | 2026-12-07 | ₹820.25 | -14.6% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.1% under the year's high ₹1,473.80 (2025-07-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.1% from ₹756.85 (2026-02-02) to ₹1,029.95 (2026-04-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.8%, 6.7%, 4.2%, 5.3%, 4.0%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 23.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 31.5% from the left peak ₹1,029.95 (2026-04-28) to the low ₹706.00 (2026-09-18) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 31.5% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 5.6% over the same weeks: 5.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 15 of the cup's 22 weekly closes (68.2%) in its lower third (≤ ₹813.98) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.3 months, 2026-04-28 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 49 sessions (9.8 weeks) from 2026-09-25 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹774.05 on 2026-10-26, 7.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 13.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹774.05 against the base's midpoint ₹867.98 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹774.05 against the 10-week average ₹815.05 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 19.4% from the pivot ₹960.00 (a big cup: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹960.00 is 6.8% below the left peak ₹1,029.95 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-18 | 18.5% | Breakout on 2026-04-17 over the pivot ₹873.25 on volume +55.2% vs normal; last close ₹820.25, -6.1% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, no wedge |
| 2026-08-05 | 10.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-08-27 | 17.8% | Cup without a handle: the right side ran past the left peak ₹858.70 on 2026-09-25 without a pullback of a week | no | clear uptrend, prior uptrend, vs market, rounded, base length |
| 2026-09-25 | 17.4% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
