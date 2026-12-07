# IIFLCAPS — IIFL Capital Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 6 sessions; pivot ₹351.45 is 3.5% above the last close ₹339.65.** Does not qualify — fails clear uptrend, rounded, base length, above 10wk.

![weekly chart](../charts/IIFLCAPS.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹339.65 | ₹411.30 | ₹240.40 | 17.4% | ₹343.07 | ₹341.13 | 1,692,271 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-05-08 | ₹368.40 | |
| Cup low | 2026-11-23 | ₹303.05 | 17.7% below the peak |
| Handle starts (the pivot) | 2026-11-30 | ₹351.45 | 4.6% below the left peak |
| Handle low | 2026-12-07 | ₹336.35 | 4.3% below the pivot |
| Last close | 2026-12-07 | ₹339.65 | -3.4% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.4% under the year's high ₹411.30 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.1% from ₹208.00 (2025-05-07) to ₹368.40 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 13.1%, 3.4%, 3.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-08) traded 168.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.7% from the left peak ₹368.40 (2026-05-08) to the low ₹303.05 (2026-11-23) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.7% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.7% against the Nifty 500's 10.0% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 1 of the cup's 30 weekly closes (3.3%) in its lower third (≤ ₹324.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 7.0 months, 2026-05-08 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-11-30 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹336.35 on 2026-12-07, 0.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹336.35 against the base's midpoint ₹335.73 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹336.35 against the 10-week average ₹343.07 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 4.3% from the pivot ₹351.45 (a big cup: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹351.45 is 4.6% below the left peak ₹368.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-28 | 25.6% | Cup without a handle: the right side ran past the left peak ₹386.90 on 2026-01-06 without a pullback of a week | no | vs market, base length |
| 2026-01-07 | 11.2% | Base failed — the handle broke the cup's low | no | depth, vs market, rounded, base length, handle length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
