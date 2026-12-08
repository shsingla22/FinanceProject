# GRASIM — Grasim Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 20 sessions; pivot ₹3,250.00 is 5.7% above the last close ₹3,075.00.** Does not qualify — fails rounded, upper half, above 10wk.

![weekly chart with the general market](../charts/GRASIM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +12.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,075.00 | ₹3,411.10 | ₹2,502.50 | 9.8% | ₹3,025.55 | ₹3,127.76 | 649,833 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹3,411.10 | 2026-08-10 | ₹3,411.10 |
| cup low −17% ₹2,828.20 | 2026-10-22 | ₹2,828.20 |
| Pivot | 2026-11-08 | ₹3,250.00 |
| Last close | 2026-12-07 | ₹3,075.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 36.3% from ₹2,502.50 (2026-03-23) to ₹3,411.10 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 8.4%, 7.6%, 3.6%, 5.1%, 7.5%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 30.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 17.1% from the left peak ₹3,411.10 (2026-08-10) to the low ₹2,828.20 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 17.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.1% against the Nifty 500's 9.0% over the same weeks: 1.9x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 5 of the cup's 13 weekly closes (38.5%) in its lower third (≤ ₹3,022.50) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 3.9 months, 2026-08-10 to 2026-12-07 | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-08 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹3,006.20 on 2026-12-07, 4.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 96.3% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹3,006.20 against the base's midpoint ₹3,119.65 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹3,006.20 against the 10-week average ₹3,025.55 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.5% from the pivot ₹3,250.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹3,250.00 is 4.7% below the left peak ₹3,411.10 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-10 | Second base forming for 82 sessions; pivot ₹3,411.10 is 10.9% above the last close ₹3,075.00 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Base on top of base | 2026-05-21 | Breakout on 2026-08-03 over the pivot ₹3,246.00 on volume -44.7% vs normal; last close ₹3,075.00, -5.3% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Cup with handle | 2026-02-11 | Breakout on 2026-05-21 over the pivot ₹3,007.30 on volume +304.7% vs normal; last close ₹3,075.00, +2.3% from the pivot | no | prior uptrend, shakeout |
| Base on top of base | 2025-10-27 | Breakout on 2026-05-11 over the pivot ₹2,980.40 on volume -43.4% vs normal; last close ₹3,075.00, +3.2% from the pivot (the same base also meets the base on top of base and flat base rules) | no | prior uptrend, on top, breakout volume |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-04 over the pivot ₹2,848.20 on volume -1.3% vs normal; last close ₹3,075.00, +8.0% from the pivot | no | prior uptrend, second length, market new lows, breakout volume |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹2,668.40 on volume -16.0% vs normal; last close ₹3,075.00, +15.2% from the pivot | no | prior uptrend, base length, second bottom, upper half, above 10wk, breakout volume |
| Cup with handle | 2025-10-29 | Breakout on 2026-02-09 over the pivot ₹2,893.00 on volume +16.9% vs normal; last close ₹3,075.00, +6.3% from the pivot | no | depth, vs market, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2025-10-29 | Breakout on 2026-02-09 over the pivot ₹2,891.20 on volume +16.9% vs normal; last close ₹3,075.00, +6.4% from the pivot | no | depth, vs market, second bottom, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
