# SHYAMMETL — Shyam Metalics and Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-04-27 over the pivot ₹880.00 on volume +941.9% vs normal; last close ₹1,353.90, +53.9% from the pivot.** Does not qualify — fails clear uptrend, base length, upper half, above 10wk.

![weekly chart](../charts/SHYAMMETL.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,353.90 | ₹1,427.00 | ₹746.00 | 5.1% | ₹1,253.11 | ₹1,094.32 | 435,061 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-02-11 | ₹912.80 | |
| Cup low | 2026-03-16 | ₹746.00 | 18.3% below the peak |
| Handle starts (the pivot) | 2026-04-16 | ₹880.00 | 3.6% below the left peak |
| Handle low | 2026-04-23 | ₹802.30 | 8.8% below the pivot |
| Breakout | 2026-04-27 | ₹886.15 | volume 2,892,957 |
| Last close | 2026-12-07 | ₹1,353.90 | +53.9% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.8% under the year's high ₹1,001.00 (2025-07-31); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 35.5% from ₹673.50 (2025-02-19) to ₹912.80 (2026-02-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 9.9%, 8.0%, 8.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 52.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-20, 2026-04-10); 1 such down week(s) (2026-04-24) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 18.3% from the left peak ₹912.80 (2026-02-11) to the low ₹746.00 (2026-03-16) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 18.3% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.3% against the Nifty 500's 10.1% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 5 of the cup's 9 weekly closes (55.6%) in its lower third (≤ ₹801.60) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-02-11 to 2026-04-27 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 7 sessions (1.4 weeks) from 2026-04-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹802.30 on 2026-04-23, 5.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 81.9% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹802.30 against the base's midpoint ₹829.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹802.30 against the 10-week average ₹816.34 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 8.8% from the pivot ₹880.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹880.00 is 3.6% below the left peak ₹912.80 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +941.9% against the 50-day average on 2026-04-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹886.15, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2025-10-06 | 23.6% | Breakout on 2026-02-09 over the pivot ₹872.90 on volume +113.8% vs normal; last close ₹1,353.90, +55.1% from the pivot | no | vs market, shakeout, upper half, no wedge |
| 2026-07-20 | 11.0% | Cup without a handle: the right side ran past the left peak ₹1,090.00 on 2026-09-23 without a pullback of a week | no | depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
