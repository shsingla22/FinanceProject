# NUVAMA — Nuvama Wealth Management Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹1,913.70 is 6.4% above the last close ₹1,799.00.** Does not qualify — fails depth, vs market, rounded, base length, upper half, above 10wk.

![weekly chart](../charts/NUVAMA.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,799.00 | ₹2,066.00 | ₹1,096.90 | 12.9% | ₹1,787.46 | ₹1,752.79 | 418,885 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-11-12 | ₹1,964.30 | |
| Cup low | 2026-11-25 | ₹1,747.20 | 11.1% below the peak |
| Handle starts (the pivot) | 2026-12-01 | ₹1,913.70 | 2.6% below the left peak |
| Handle low | 2026-12-07 | ₹1,770.00 | 7.5% below the pivot |
| Last close | 2026-12-07 | ₹1,799.00 | -6.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.9% under the year's high ₹2,066.00 (2026-07-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.1% from ₹1,096.90 (2026-03-23) to ₹1,964.30 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 6.7%, 6.5%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 69.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.1% from the left peak ₹1,964.30 (2026-11-12) to the low ₹1,747.20 (2026-11-25) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.1% against the Nifty 500's 1.4% over the same weeks: 7.8x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 0 of the cup's 3 weekly closes (0.0%) in its lower third (≤ ₹1,819.57) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.8 months, 2026-11-12 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,770.00 on 2026-12-07, 1.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,770.00 against the base's midpoint ₹1,855.75 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,770.00 against the 10-week average ₹1,787.46 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 7.5% from the pivot ₹1,913.70 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,913.70 is 2.6% below the left peak ₹1,964.30 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-26 | 20.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-08 | 14.0% | Cup without a handle: the right side ran past the left peak ₹1,647.90 on 2026-06-17 without a pullback of a week | no | clear uptrend, vs market, rounded, base length |
| 2026-07-24 | 23.6% | Handle forming for 17 sessions; pivot ₹1,964.30 is 9.2% above the last close ₹1,799.00 | no | vs market, rounded, upper half, above 10wk |
| 2026-09-02 | 15.7% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| 2026-10-06 | 15.5% | Cup without a handle: the right side ran past the left peak ₹1,886.50 on 2026-11-09 without a pullback of a week | no | vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
