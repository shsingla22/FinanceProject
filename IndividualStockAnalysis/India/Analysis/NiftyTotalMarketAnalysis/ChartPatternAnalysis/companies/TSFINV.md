# TSFINV — TSF Investments Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 101 sessions; pivot ₹467.35 is 3.5% above the last close ₹451.60.** Does not qualify — fails clear uptrend, vs market, handle length, upper half, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/TSFINV.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹451.60 | ₹524.95 | ₹331.70 | 14.0% | ₹418.94 | ₹424.28 | 78,364 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹493.45 | 2026-07-14 | ₹493.45 |
| 1st bottom | 2026-07-24 | ₹424.85 |
| middle of the W | 2026-08-05 | ₹471.50 |
| 2nd bottom -3.6% | 2026-08-17 | ₹409.60 |
| Pivot | 2026-09-22 | ₹467.35 |
| Last close | 2026-12-07 | ₹451.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.7% under the year's high ₹701.50 (2025-10-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 48.8% from ₹331.70 (2026-03-30) to ₹493.45 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 4.9%, 8.5%, 6.1%, 7.8%, 5.8%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 61.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-01) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.0% from the peak ₹493.45 (2026-07-14) to the low ₹409.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 1.9% over the same weeks: 9.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-14 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹409.60 (2026-08-17) is -3.6% against the first ₹424.85 (2026-07-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹471.50 (2026-08-05) is 4.4% below the peak ₹493.45 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹467.35 (2026-09-22) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 52 sessions (10.4 weeks) from 2026-09-22 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹373.05 on 2026-10-23, 17.4% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 53.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹373.05 against the base's midpoint ₹451.52 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹373.05 against the 10-week average ₹418.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 20.2% from the pivot ₹467.35 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Second base forming for 104 sessions; pivot ₹493.45 is 9.3% above the last close ₹451.60 | no | clear uptrend, on top |
| Cup with handle | 2026-09-22 | Breakout on 2026-11-27 over the pivot ₹440.00 on volume +63.8% vs normal; last close ₹451.60, +2.6% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Cup with handle | 2026-02-04 | Breakout on 2026-06-29 over the pivot ₹433.65 on volume +1597.3% vs normal; last close ₹451.60, +4.1% from the pivot | no | clear uptrend, rounded, handle length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-29 over the pivot ₹429.90 on volume +1597.3% vs normal; last close ₹451.60, +5.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-05-07 | Breakout on 2026-06-29 over the pivot ₹429.90 on volume +1597.3% vs normal; last close ₹451.60, +5.0% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-04-20 | Breakout on 2026-06-29 over the pivot ₹433.65 on volume +1597.3% vs normal; last close ₹451.60, +4.1% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
