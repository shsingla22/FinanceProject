# SUDARSCHEM — Sudarshan Chemical Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 16 sessions; pivot ₹1,191.00 is 6.8% above the last close ₹1,115.60.** Does not qualify — fails vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/SUDARSCHEM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +9.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,115.60 | ₹1,347.00 | ₹726.40 | 17.2% | ₹1,099.31 | ₹1,081.49 | 214,777 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,302.80 | 2026-10-07 | ₹1,302.80 |
| cup low −24% ₹988.50 | 2026-10-30 | ₹988.50 |
| Pivot | 2026-11-13 | ₹1,191.00 |
| Last close | 2026-12-07 | ₹1,115.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.4% under the year's high ₹1,406.20 (2025-09-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 79.4% from ₹726.40 (2026-03-30) to ₹1,302.80 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 13.4%, 4.2%, 9.3%, 8.0%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 56.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 24.1% from the left peak ₹1,302.80 (2026-10-07) to the low ₹988.50 (2026-10-30) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 24.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.1% against the Nifty 500's 3.8% over the same weeks: 6.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 3 of the cup's 6 weekly closes (50.0%) in its lower third (≤ ₹1,093.27) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.0 months, 2026-10-07 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,049.90 on 2026-12-04, 6.8% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 37.2% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,049.90 against the base's midpoint ₹1,145.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,049.90 against the 10-week average ₹1,111.90 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.8% from the pivot ₹1,191.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹1,191.00 is 8.6% below the left peak ₹1,302.80 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-31 | Second base forming for 67 sessions; pivot ₹1,347.00 is 20.7% above the last close ₹1,115.60 | no | clear uptrend |
| Ascending base | 2026-10-29 | Ascending base forming for 27 sessions; pivot ₹1,191.00 is 6.8% above the last close ₹1,115.60 (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-07-14 | Breakout on 2026-08-06 over the pivot ₹1,096.00 on volume +87.3% vs normal; last close ₹1,115.60, +1.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-06-18 | Breakout on 2026-07-10 over the pivot ₹954.90 on volume +124.9% vs normal; last close ₹1,115.60, +16.8% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
