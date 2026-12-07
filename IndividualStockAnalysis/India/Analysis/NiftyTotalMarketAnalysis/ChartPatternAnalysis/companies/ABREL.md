# ABREL — Aditya Birla Real Estate Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 8 sessions; pivot ₹1,335.20 is 6.1% above the last close ₹1,258.40.** Does not qualify — fails clear uptrend, vs market.

![weekly chart](../charts/ABREL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,258.40 | ₹1,839.00 | ₹995.00 | 31.6% | ₹1,152.13 | ₹1,266.75 | 317,757 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-24 | ₹1,486.00 | |
| Cup low | 2026-10-30 | ₹995.00 | 33.0% below the peak |
| Handle starts (the pivot) | 2026-11-26 | ₹1,335.20 | 10.1% below the left peak |
| Handle low | 2026-12-07 | ₹1,250.10 | 6.4% below the pivot |
| Last close | 2026-12-07 | ₹1,258.40 | -5.8% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.4% under the year's high ₹1,965.30 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 37.6% from ₹1,080.10 (2026-03-16) to ₹1,486.00 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 10.0%, 4.8%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 25.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-10-30) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 33.0% from the left peak ₹1,486.00 (2026-08-24) to the low ₹995.00 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 33.0% deep | ❌ **fail** |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.0% against the Nifty 500's 9.2% over the same weeks: 3.6x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 6 of the cup's 14 weekly closes (42.9%) in its lower third (≤ ₹1,158.67) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-24 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 8 sessions (1.6 weeks) from 2026-11-26 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,250.10 on 2026-12-07, 1.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 49.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,250.10 against the base's midpoint ₹1,240.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,250.10 against the 10-week average ₹1,152.13 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 6.4% from the pivot ₹1,335.20 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,335.20 is 10.1% below the left peak ₹1,486.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-12-05 | 12.5% | Base failed — the handle broke the cup's low | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk |
| 2026-05-07 | 27.7% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
