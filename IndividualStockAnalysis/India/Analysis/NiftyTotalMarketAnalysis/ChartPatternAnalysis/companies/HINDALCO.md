# HINDALCO — Hindalco Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹971.65 is 4.9% above the last close ₹925.90.** Does not qualify — fails rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/HINDALCO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +14.2%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹925.90 | ₹1,176.00 | ₹800.95 | 21.3% | ₹914.54 | ₹976.64 | 6,125,360 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹1,087.95 | 2026-08-12 | ₹1,087.95 |
| cup low −22% ₹851.10 | 2026-10-26 | ₹851.10 |
| Pivot | 2026-11-08 | ₹971.65 |
| Last close | 2026-12-07 | ₹925.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.5% under the year's high ₹1,176.00 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹657.50 (2025-08-12) to ₹1,087.95 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 9.1%, 5.5%, 7.5%, 6.0%, 3.2%, 2.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 85.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 3 such down week(s) (2026-11-13, 2026-11-20, 2026-11-27) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 21.8% from the left peak ₹1,087.95 (2026-08-12) to the low ₹851.10 (2026-10-26) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 21.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.8% against the Nifty 500's 9.5% over the same weeks: 2.3x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 13 weekly closes (30.8%) in its lower third (≤ ₹930.05) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.8 months, 2026-08-12 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹879.30 on 2026-11-25, 4.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 158.6% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹879.30 against the base's midpoint ₹969.53 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹879.30 against the 10-week average ₹919.77 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 9.5% from the pivot ₹971.65 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹971.65 is 10.7% below the left peak ₹1,087.95 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-29 | Right side of the W forming for 132 sessions; pivot ₹1,087.95 is 17.5% above the last close ₹925.90 | no | vs market, base length, second bottom |
| Flat base | 2026-11-08 | Flat base forming for 20 sessions; pivot ₹971.65 is 4.9% above the last close ₹925.90 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-08-12 | Second base forming for 80 sessions; pivot ₹1,087.95 is 17.5% above the last close ₹925.90 | no | clear uptrend, on top |
| Flat base | 2026-07-14 | Breakout on 2026-08-04 over the pivot ₹998.00 on volume +34.8% vs normal; last close ₹925.90, -7.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-14 over the pivot ₹1,082.40 on volume -23.9% vs normal; last close ₹925.90, -14.5% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume |
| Flat base | 2026-01-29 | Breakout on 2026-04-16 over the pivot ₹1,038.00 on volume +53.2% vs normal; last close ₹925.90, -10.8% from the pivot | no | flat depth |
| Base on top of base | 2026-03-05 | Breakout on 2026-04-09 over the pivot ₹983.50 on volume +35.5% vs normal; last close ₹925.90, -5.9% from the pivot | no | on top, breakout volume |
| Double bottom | 2026-01-29 | Breakout on 2026-03-05 over the pivot ₹946.90 on volume +161.4% vs normal; last close ₹925.90, -2.2% from the pivot | no | vs market, base length, second bottom, upper half, above 10wk |
| Base on top of base | 2026-01-06 | Breakout on 2026-01-28 over the pivot ₹985.00 on volume +141.0% vs normal; last close ₹925.90, -6.0% from the pivot | no | second length |
| Flat base | 2025-10-30 | Breakout on 2025-12-22 over the pivot ₹864.40 on volume -16.8% vs normal; last close ₹925.90, +7.1% from the pivot | no | breakout volume |
| Ascending base | 2025-01-21 | Breakout on 2025-12-22 over the pivot ₹864.00 on volume -16.8% vs normal; last close ₹925.90, +7.2% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
