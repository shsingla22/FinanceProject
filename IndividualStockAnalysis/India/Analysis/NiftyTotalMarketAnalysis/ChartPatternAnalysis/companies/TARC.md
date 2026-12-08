# TARC — TARC Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 5 sessions; pivot ₹135.50 is 6.1% above the last close ₹127.74.** Does not qualify — fails clear uptrend, vs market, rounded, base length, upper half.

![weekly chart with the general market](../charts/TARC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -18.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹127.74 | ₹186.30 | ₹106.21 | 31.4% | ₹121.58 | ₹125.43 | 1,328,979 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹139.40 | 2026-11-11 | ₹139.40 |
| cup low −16% ₹117.00 | 2026-11-25 | ₹117.00 |
| Pivot | 2026-12-01 | ₹135.50 |
| Last close | 2026-12-07 | ₹127.74 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.2% under the year's high ₹186.30 (2026-01-07) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 31.2% from ₹106.21 (2026-10-30) to ₹139.40 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 11.6%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 45.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 16.1% from the left peak ₹139.40 (2026-11-11) to the low ₹117.00 (2026-11-25) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 16.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.1% against the Nifty 500's 1.4% over the same weeks: 11.4x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 2 of the cup's 4 weekly closes (50.0%) in its lower third (≤ ₹124.47) | ❌ **fail** |
| Cup · core | The base can be 3–6 months long. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 5 sessions (1.0 weeks) from 2026-12-01 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹124.99 on 2026-12-07, 1.3% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 41.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹124.99 against the base's midpoint ₹128.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹124.99 against the 10-week average ₹121.58 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.8% from the pivot ₹135.50 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹135.50 is 2.8% below the left peak ₹139.40 | ❌ **fail** |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-12 | Right side of the W forming for 201 sessions; pivot ₹139.40 is 9.1% above the last close ₹127.74 | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-07-07 | Right side of the W forming for 106 sessions; pivot ₹139.40 is 9.1% above the last close ₹127.74 | no | clear uptrend, vs market, second bottom, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-07-29 | Right side of the W forming for 90 sessions; pivot ₹139.40 is 9.1% above the last close ₹127.74 | no | clear uptrend, prior uptrend, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-11-11 | Second base forming for 18 sessions; pivot ₹139.40 is 9.1% above the last close ₹127.74 (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, second length, market new lows |
| Flat base | 2026-10-14 | Breakout on 2026-11-11 over the pivot ₹130.48 on volume +139.2% vs normal; last close ₹127.74, -2.1% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |
| Cup with handle | 2025-10-31 | Breakout on 2025-12-26 over the pivot ₹159.80 on volume +300.3% vs normal; last close ₹127.74, -20.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Flat base | 2025-12-01 | Breakout on 2025-12-26 over the pivot ₹159.80 on volume +300.3% vs normal; last close ₹127.74, -20.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
