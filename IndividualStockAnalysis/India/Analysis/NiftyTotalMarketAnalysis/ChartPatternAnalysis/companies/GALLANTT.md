# GALLANTT — Gallantt Ispat Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 116 sessions; pivot ₹678.85 is 23.1% above the last close ₹551.30.** Does not qualify — fails clear uptrend, vs market, second bottom, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/GALLANTT.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -6.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹551.30 | ₹948.00 | ₹496.25 | 41.9% | ₹544.48 | ₹592.28 | 2,250,960 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹749.00 | 2026-06-22 | ₹749.00 |
| 1st bottom | 2026-07-24 | ₹513.10 |
| middle of the W | 2026-08-03 | ₹644.00 |
| 2nd bottom +1.5% | 2026-09-17 | ₹521.00 |
| Pivot | 2026-10-19 | ₹678.85 |
| Last close | 2026-12-07 | ₹551.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹948.00 (2026-04-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.9% from ₹438.35 (2025-06-18) to ₹749.00 (2026-06-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 13.0%, 7.5%, 9.5%, 5.6%, 3.9%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 3.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 2 such down week(s) (2026-07-24, 2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.5% from the peak ₹749.00 (2026-06-22) to the low ₹513.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.5% against the Nifty 500's 2.2% over the same weeks: 14.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 5.5 months, 2026-06-22 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹521.00 (2026-09-17) is +1.5% against the first ₹513.10 (2026-07-24) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹644.00 (2026-08-03) is 14.0% below the peak ₹749.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹678.85 (2026-10-19) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹505.10 on 2026-11-02, 7.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 9.1% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹505.10 against the base's midpoint ₹631.05 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹505.10 against the 10-week average ₹547.22 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 25.6% from the pivot ₹678.85 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-08-05 | Breakout on 2026-04-15 over the pivot ₹680.80 on volume +1283.9% vs normal; last close ₹551.30, -19.0% from the pivot | no | vs market, base length, middle |
| Cup with handle | 2025-11-18 | Breakout on 2026-04-07 over the pivot ₹610.00 on volume +24607.2% vs normal; last close ₹551.30, -9.6% from the pivot | no | clear uptrend, vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2025-11-18 | Breakout on 2026-04-07 over the pivot ₹584.00 on volume +24607.2% vs normal; last close ₹551.30, -5.6% from the pivot | no | clear uptrend, vs market, second bottom, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-02-05 | Breakout on 2026-04-07 over the pivot ₹584.00 on volume +24607.2% vs normal; last close ₹551.30, -5.6% from the pivot | no | clear uptrend, base length, second bottom, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-02-05 | Breakout on 2026-04-07 over the pivot ₹610.00 on volume +24607.2% vs normal; last close ₹551.30, -9.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Flat base | 2026-01-09 | Breakout on 2026-02-04 over the pivot ₹582.20 on volume -27.5% vs normal; last close ₹551.30, -5.3% from the pivot | no | clear uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
