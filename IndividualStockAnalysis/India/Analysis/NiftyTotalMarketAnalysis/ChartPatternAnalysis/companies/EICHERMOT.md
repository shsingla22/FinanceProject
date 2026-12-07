# EICHERMOT — Eicher Motors Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 9 sessions; pivot ₹8,360.00 is 3.1% above the last close ₹8,110.00.** Does not qualify — fails rounded.

![weekly chart](../charts/EICHERMOT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹8,110.00 | ₹8,360.00 | ₹6,442.00 | 3.0% | ₹7,624.80 | ₹7,561.32 | 546,130 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-08-17 | ₹8,165.00 | |
| Cup low | 2026-10-08 | ₹6,767.50 | 17.1% below the peak |
| Handle starts (the pivot) | 2026-11-25 | ₹8,360.00 | -2.4% below the left peak |
| Handle low | 2026-12-02 | ₹7,890.50 | 5.6% below the pivot |
| Last close | 2026-12-07 | ₹8,110.00 | -3.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.8% under the year's high ₹8,230.00 (2026-02-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.1% from ₹5,588.00 (2025-08-07) to ₹8,165.00 (2026-08-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 7.8%, 5.0%, 7.6%, 4.5%, 4.4%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 78.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹8,165.00 (2026-08-17) to the low ₹6,767.50 (2026-10-08) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 8.5% over the same weeks: 2.0x | ✅ pass |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 4 of the cup's 12 weekly closes (33.3%) in its lower third (≤ ₹7,233.33) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.7 months, 2026-08-17 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹7,890.50 on 2026-12-02, 1.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 93.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹7,890.50 against the base's midpoint ₹7,466.25 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹7,890.50 against the 10-week average ₹7,505.80 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 5.6% from the pivot ₹8,360.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹8,360.00 is -2.4% ABOVE the left peak ₹8,165.00 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal. | no breakout yet | — n/a |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-01-09 | 11.5% | Breakout on 2026-02-11 over the pivot ₹7,328.00 on volume +447.2% vs normal; last close ₹8,110.00, +10.7% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| 2026-02-27 | 21.7% | Breakout on 2026-06-15 over the pivot ₹7,471.50 on volume +31.3% vs normal; last close ₹8,110.00, +8.5% from the pivot | no | upper half, above 10wk, no wedge, breakout volume |
| 2026-06-25 | 10.5% | Breakout on 2026-07-21 over the pivot ₹7,603.00 on volume -24.3% vs normal; last close ₹8,110.00, +6.7% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
