# LALPATHLAB — Dr. Lal Path Labs Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 19 sessions; pivot ₹2,079.00 is 3.6% above the last close ₹2,006.60.** Does not qualify — fails depth, rounded, base length, above 10wk, no wedge.

![weekly chart with the general market](../charts/LALPATHLAB.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +31.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,006.60 | ₹2,079.00 | ₹1,272.60 | 3.5% | ₹1,952.68 | ₹1,841.07 | 336,187 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹2,038.60 | 2026-09-16 | ₹2,038.60 |
| cup low −12% ₹1,797.80 | 2026-10-26 | ₹1,797.80 |
| Pivot | 2026-11-09 | ₹2,079.00 |
| Last close | 2026-12-07 | ₹2,006.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 60.2% from ₹1,272.60 (2026-03-23) to ₹2,038.60 (2026-09-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 10.2%, 5.1%, 4.4%, 4.9%, 4.6%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 11.8% from the left peak ₹2,038.60 (2026-09-16) to the low ₹1,797.80 (2026-10-26) | ❌ **fail** |
| Cup | The usual range tops out a little above 33%. | 11.8% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.8% against the Nifty 500's 6.6% over the same weeks: 1.8x | ✅ pass |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 7 weekly closes (28.6%) in its lower third (≤ ₹1,878.07) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 2.7 months, 2026-09-16 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,940.00 on 2026-11-20, 2.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,940.00 against the base's midpoint ₹1,918.20 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,940.00 against the 10-week average ₹1,940.02 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.7% from the pivot ₹2,079.00 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹2,079.00 is -2.0% ABOVE the left peak ₹2,038.60 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-27 | Second base forming for 92 sessions; pivot ₹2,079.00 is 3.6% above the last close ₹2,006.60 (the same base also meets the base on top of base and flat base rules) | no | clear uptrend |
| Double bottom | 2026-09-16 | Breakout on 2026-11-04 over the pivot ₹2,027.60 on volume +170.3% vs normal; last close ₹2,006.60, -1.0% from the pivot | no | depth, base length |
| Base on top of base | 2026-05-19 | Breakout on 2026-07-27 over the pivot ₹1,803.00 on volume +321.9% vs normal; last close ₹2,006.60, +11.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-11-19 | Breakout on 2026-05-04 over the pivot ₹1,474.00 on volume +2503.1% vs normal; last close ₹2,006.60, +36.1% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |
| Flat base | 2026-01-01 | Breakout on 2026-05-04 over the pivot ₹1,520.00 on volume +2503.1% vs normal; last close ₹2,006.60, +32.0% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-02-10 | Breakout on 2026-05-04 over the pivot ₹1,474.00 on volume +2503.1% vs normal; last close ₹2,006.60, +36.1% from the pivot | no | clear uptrend, on top |
| Double bottom | 2026-02-11 | Breakout on 2026-04-22 over the pivot ₹1,449.00 on volume +304.3% vs normal; last close ₹2,006.60, +38.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length, second bottom |
| Double bottom | 2026-01-01 | Breakout on 2026-02-10 over the pivot ₹1,455.00 on volume -14.5% vs normal; last close ₹2,006.60, +37.9% from the pivot | no | clear uptrend, depth, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
