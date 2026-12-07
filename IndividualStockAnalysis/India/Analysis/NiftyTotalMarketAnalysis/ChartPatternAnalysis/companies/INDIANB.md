# INDIANB — Indian Bank

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 11 sessions; pivot ₹964.45 is 4.0% above the last close ₹927.30.** Does not qualify — fails vs market, base length.

![weekly chart](../charts/INDIANB.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹927.30 | ₹1,000.90 | ₹764.05 | 7.3% | ₹893.48 | ₹863.02 | 1,659,243 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-04-15 | ₹1,000.90 | |
| Cup low | 2026-07-08 | ₹769.25 | 23.1% below the peak |
| Handle starts (the pivot) | 2026-11-20 | ₹964.45 | 3.6% below the left peak |
| Handle low | 2026-12-04 | ₹899.00 | 6.8% below the pivot |
| Last close | 2026-12-07 | ₹927.30 | -3.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 93.3% from ₹517.85 (2025-04-07) to ₹1,000.90 (2026-04-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 7.0%, 6.6%, 4.1%, 4.3%, 6.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-25) traded 32.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10, 2026-10-16, 2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 23.1% from the left peak ₹1,000.90 (2026-04-15) to the low ₹769.25 (2026-07-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 23.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.1% against the Nifty 500's 4.7% over the same weeks: 4.9x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 10 of the cup's 17 weekly closes (58.8%) in its lower third (≤ ₹846.47) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 7.8 months, 2026-04-15 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 11 sessions (2.2 weeks) from 2026-11-20 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹899.00 on 2026-12-04, 2.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 109.0% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹899.00 against the base's midpoint ₹885.08 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹899.00 against the 10-week average ₹880.06 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.8% from the pivot ₹964.45 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹964.45 is 3.6% below the left peak ₹1,000.90 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-11-18 | 14.6% | Breakout on 2026-01-22 over the pivot ₹872.80 on volume +182.4% vs normal; last close ₹927.30, +6.2% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| 2026-02-27 | 16.7% | Breakout on 2026-04-08 over the pivot ₹919.60 on volume +22.4% vs normal; last close ₹927.30, +0.8% from the pivot | no | base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| 2026-06-18 | 13.1% | Breakout on 2026-08-06 over the pivot ₹874.90 on volume -23.9% vs normal; last close ₹927.30, +6.0% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume |
| 2026-09-03 | 13.2% | Breakout on 2026-11-05 over the pivot ₹876.50 on volume +236.9% vs normal; last close ₹927.30, +5.8% from the pivot | no | rounded, base length, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
