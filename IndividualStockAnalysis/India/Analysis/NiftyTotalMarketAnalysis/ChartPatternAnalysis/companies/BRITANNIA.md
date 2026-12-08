# BRITANNIA — Britannia Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Breakout on 2026-11-26 over the pivot ₹5,098.30 on volume +187.9% vs normal; last close ₹4,944.00, -3.0% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, upper half, above 10wk, no wedge.

![weekly chart with the general market](../charts/BRITANNIA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -15.0%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,944.00 | ₹6,271.00 | ₹4,499.90 | 21.2% | ₹4,810.54 | ₹5,093.95 | 347,056 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹5,689.50 | 2026-08-13 | ₹5,689.50 |
| cup low −21% ₹4,499.90 | 2026-10-28 | ₹4,499.90 |
| Pivot | 2026-11-06 | ₹5,098.30 |
| Breakout | 2026-11-26 | ₹5,185.00 |
| Last close | 2026-12-07 | ₹4,944.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.2% under the year's high ₹6,336.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 13.0% from ₹5,035.00 (2026-06-04) to ₹5,689.50 (2026-08-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 10.7%, 2.8%, 4.9%, 7.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 69.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 20.9% from the left peak ₹5,689.50 (2026-08-13) to the low ₹4,499.90 (2026-10-28) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 20.9% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.9% against the Nifty 500's 9.4% over the same weeks: 2.2x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 6 of the cup's 13 weekly closes (46.2%) in its lower third (≤ ₹4,896.43) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 3.4 months, 2026-08-13 to 2026-11-26 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 13 sessions (2.6 weeks) from 2026-11-06 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,673.20 on 2026-11-18, 0.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 14.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,673.20 against the base's midpoint ₹5,094.70 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,673.20 against the 10-week average ₹4,768.51 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 8.3% from the pivot ₹5,098.30 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹5,098.30 is 10.4% below the left peak ₹5,689.50 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | +187.9% against the 50-day average on 2026-11-26 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,185.00, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-15 | Breakout on 2026-11-26 over the pivot ₹5,098.30 on volume +187.9% vs normal; last close ₹4,944.00, -3.0% from the pivot | no | clear uptrend, prior uptrend |
| Cup with handle | 2025-09-04 | Breakout on 2026-02-18 over the pivot ₹6,156.00 on volume -36.9% vs normal; last close ₹4,944.00, -19.7% from the pivot — since fallen below the base's last low | no | depth, rounded, shakeout, upper half, no wedge, breakout volume |
| Double bottom | 2025-09-04 | Breakout on 2026-02-11 over the pivot ₹5,975.50 on volume +158.8% vs normal; last close ₹4,944.00, -17.3% from the pivot — since fallen below the base's last low | no | depth, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
