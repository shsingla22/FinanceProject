# HEXT — Hexaware Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-07-13 over the pivot ₹563.75 on volume -10.7% vs normal; last close ₹490.65, -13.0% from the pivot — since fallen below the handle's low.** Does not qualify — fails clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume.

![weekly chart](../charts/HEXT.png)

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹490.65 | ₹807.75 | ₹400.20 | 39.3% | ₹517.23 | ₹525.13 | 1,352,218 |

## The pattern

| | Date | Price | |
|---|---|---:|---|
| Left peak | 2026-06-02 | ₹552.50 | |
| Cup low | 2026-06-19 | ₹472.00 | 14.6% below the peak |
| Handle starts (the pivot) | 2026-07-03 | ₹563.75 | -2.0% below the left peak |
| Handle low | 2026-07-09 | ₹512.50 | 9.1% below the pivot |
| Breakout | 2026-07-13 | ₹566.20 | volume 1,152,642 |
| Last close | 2026-12-07 | ₹490.65 | -13.0% from the pivot |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and the report's notes.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.6% under the year's high ₹900.00 (2025-07-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.1% from ₹400.20 (2026-03-12) to ₹552.50 (2026-06-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.5%; the stock's usual weekly range 7.4%); ranges 10.9%, 9.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 18.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-07-03, 2026-07-10); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 14.6% from the left peak ₹552.50 (2026-06-02) to the low ₹472.00 (2026-06-19) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 14.6% deep | ✅ pass |
| Cup · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.6% against the Nifty 500's 1.8% over the same weeks: 8.1x | ❌ **fail** |
| Cup · core | The bottom should be a rounded U rather than a narrow V. | 2 of the cup's 5 weekly closes (40.0%) in its lower third (≤ ₹498.83) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 1.3 months, 2026-06-02 to 2026-07-13 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 6 sessions (1.2 weeks) from 2026-07-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹512.50 on 2026-07-09, 0.5% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 107.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹512.50 against the base's midpoint ₹512.25 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹512.50 against the 10-week average ₹509.69 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the cup is very big. | 9.1% from the pivot ₹563.75 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹563.75 is -2.0% ABOVE the left peak ₹552.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | -10.7% against the 50-day average on 2026-07-13 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the handle. | closed ₹566.20, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other bases found in the year

| Left peak | Depth | Stage | Qualifies | Fails |
|---|---:|---|---|---|
| 2026-07-29 | 23.5% | Base failed — the handle broke the cup's low | no | clear uptrend, vs market, rounded, upper half, above 10wk, handle drop |
| 2026-10-22 | 22.6% | Cup forming — right side not yet recovered: 19.6% below the left peak, 22.6% deep so far | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume), stored in `PriceVolume/NiftyTotalMarket/`. Market: the Nifty 500.*
