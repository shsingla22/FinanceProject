# CEMPRO — Cemindia Projects Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹1,457.20 is 17.6% above the last close ₹1,239.40.** Does not qualify — fails vs market, rounded, upper half, above 10wk, handle drop.

![weekly chart](../charts/CEMPRO.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,239.40 | ₹1,649.20 | ₹503.30 | 24.9% | ₹1,271.98 | ₹1,269.55 | 423,100 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-07-21 | ₹1,649.20 | |
| Cup low | 2026-10-23 | ₹1,066.00 | 35.4% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹1,457.20 | 11.6% below the left peak |
| Handle low | 2026-12-07 | ₹1,232.30 | 15.4% below the pivot |
| Last close | 2026-12-07 | ₹1,239.40 | -14.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 227.7% from ₹503.30 (2026-03-23) to ₹1,649.20 (2026-07-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 5.3%, 14.4%, 4.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 35.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 35.4% from the left peak ₹1,649.20 (2026-07-21) to the low ₹1,066.00 (2026-10-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 35.4% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.4% against the Nifty 500's 10.0% over the same weeks: 3.5x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 7 of the cup's 19 weekly closes (36.8%) in its lower third (≤ ₹1,260.40) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 4.6 months, 2026-07-21 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,232.30 on 2026-12-07, 11.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 28.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,232.30 against the base's midpoint ₹1,357.60 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,232.30 against the 10-week average ₹1,271.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 15.4% from the pivot ₹1,457.20 (a big cup: up to 15.0% allowed) | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,457.20 is 11.6% below the left peak ₹1,649.20 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-01 | 12.2% | Base failed — the handle broke the cup's low | no | vs market, rounded, base length, upper half, above 10wk |
| 2026-02-05 | 12.9% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, base length, handle length, upper half, above 10wk |
| 2026-11-25 | 15.4% | Cup forming — right side not yet recovered: 14.9% below the left peak, 15.4% deep so far | no | clear uptrend, vs market, rounded, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
