# TECHNOE — Techno Electric & Engineering Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 17 sessions; pivot ₹1,024.00 is 6.2% above the last close ₹964.60.** Does not qualify — fails clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop.

![weekly chart](../charts/TECHNOE.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹964.60 | ₹1,383.90 | ₹802.00 | 30.3% | ₹923.69 | ₹1,001.51 | 511,638 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-09-21 | ₹1,057.25 | |
| Cup low | 2026-10-26 | ₹802.00 | 24.1% below the peak |
| Handle starts (the pivot) | 2026-11-12 | ₹1,024.00 | 3.1% below the left peak |
| Handle low | 2026-11-26 | ₹890.00 | 13.1% below the pivot |
| Last close | 2026-12-07 | ₹964.60 | -5.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.0% under the year's high ₹1,488.10 (2025-09-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.5% from ₹870.00 (2026-01-27) to ₹1,057.25 (2026-09-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 15.9%, 9.1%, 6.1%, 4.5%, 12.6%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 66.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 1 such down week(s) (2026-11-13) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.1% from the left peak ₹1,057.25 (2026-09-21) to the low ₹802.00 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.1% against the Nifty 500's 6.6% over the same weeks: 3.7x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹887.08) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹890.00 on 2026-11-26, 5.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹890.00 against the base's midpoint ₹929.62 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹890.00 against the 10-week average ₹930.52 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs rising | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 13.1% from the pivot ₹1,024.00 | ❌ **fail** |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,024.00 is 3.1% below the left peak ₹1,057.25 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-02-26 | 13.9% | Base failed — the handle broke the cup's low | no | clear uptrend, rounded, base length, upper half, above 10wk, handle drop |
| 2026-05-25 | 42.0% | Cup forming — right side not yet recovered: 30.3% below the left peak, 42.0% deep so far | no | clear uptrend, vs market, base length |
| 2026-08-11 | 12.7% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-11-12 | 13.1% | Right side at the high — handle not yet formed | no | clear uptrend, prior uptrend, vs market, rounded, base length, handle length, shakeout |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
