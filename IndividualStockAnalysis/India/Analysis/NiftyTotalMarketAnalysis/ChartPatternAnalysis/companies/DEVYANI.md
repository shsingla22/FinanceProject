# DEVYANI — Devyani International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Cup with handle: Handle forming for 18 sessions; pivot ₹133.44 is 5.1% above the last close ₹126.93.** Does not qualify — fails clear uptrend, vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/DEVYANI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -5.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹126.93 | ₹159.66 | ₹91.55 | 20.5% | ₹124.06 | ₹124.35 | 1,586,398 |

## The pattern: Cup with handle

| Point | Date | Price |
|---|---|---:|
| left peak ₹145.40 | 2026-09-22 | ₹145.40 |
| cup low −22% ₹113.29 | 2026-10-22 | ₹113.29 |
| Pivot | 2026-11-11 | ₹133.44 |
| Last close | 2026-12-07 | ₹126.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.2% under the year's high ₹186.95 (2025-09-15) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.8% from ₹91.55 (2026-04-02) to ₹145.40 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 13.0%, 5.9%, 7.3%, 6.6%, 8.2%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Cup · core | The usual correction from top to bottom varies from 12–15% to upwards of 33%; deep 50% cuts generally don't work. | 22.1% from the left peak ₹145.40 (2026-09-22) to the low ₹113.29 (2026-10-22) | ✅ pass |
| Cup | The usual range tops out a little above 33%. | 22.1% deep | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.1% against the Nifty 500's 5.8% over the same weeks: 3.8x | ❌ **fail** |
| Cup · core | The bottom of the cup should be a rounded U rather than a narrow V. | 4 of the cup's 7 weekly closes (57.1%) in its lower third (≤ ₹123.99) | ✅ pass |
| Cup · core | The base can be 3–6 months long. | 2.5 months, 2026-09-22 to 2026-12-07 | ❌ **fail** |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹118.62 on 2026-11-25, 6.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 26.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹118.62 against the base's midpoint ₹129.34 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹118.62 against the 10-week average ₹124.98 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.1% from the pivot ₹133.44 | ✅ pass |
| Pivot and breakout | Pivot points usually happen 5–10% below the stock's previous peak. | pivot ₹133.44 is 8.2% below the left peak ₹145.40 | ✅ pass |
| Pivot and breakout · core | On the breakout, volume should be at least 40–50% above normal; major breakouts +200% and more. | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹133.44 is 5.1% above the last close ₹126.93 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-25 | Second base forming for 71 sessions; pivot ₹155.95 is 22.9% above the last close ₹126.93 | no | clear uptrend, short advance |
| Ascending base | 2026-03-25 | Breakout on 2026-08-07 over the pivot ₹129.97 on volume +563.7% vs normal; last close ₹126.93, -2.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks |
| Cup with handle | 2026-04-29 | Breakout on 2026-08-05 over the pivot ₹124.00 on volume +171.6% vs normal; last close ₹126.93, +2.4% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk |
| Cup with handle | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹124.00 on volume +171.6% vs normal; last close ₹126.93, +2.4% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-04-29 | Breakout on 2026-08-05 over the pivot ₹121.38 on volume +171.6% vs normal; last close ₹126.93, +4.6% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹119.88 on volume +171.6% vs normal; last close ₹126.93, +5.9% from the pivot | no | clear uptrend, depth, vs market, base length |
| Ascending base | 2026-06-16 | Breakout on 2026-08-05 over the pivot ₹124.00 on volume +171.6% vs normal; last close ₹126.93, +2.4% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
