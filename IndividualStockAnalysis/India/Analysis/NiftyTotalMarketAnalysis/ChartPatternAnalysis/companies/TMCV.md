# TMCV — Tata Motors Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 74 sessions; pivot ₹464.40 is 9.3% above the last close ₹424.80.** Does not qualify — fails upper half, above 10wk.

![weekly chart with the general market](../charts/TMCV.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +18.3%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹424.80 | ₹509.00 | ₹346.50 | 16.5% | ₹422.61 | ₹425.10 | 7,869,289 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹487.80 | 2026-08-20 | ₹487.80 |
| 1st bottom | 2026-09-16 | ₹416.00 |
| middle of the W | 2026-09-24 | ₹456.05 |
| 2nd bottom -2.9% | 2026-10-01 | ₹404.10 |
| Pivot | 2026-11-12 | ₹464.40 |
| Last close | 2026-12-07 | ₹424.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.2% under the year's high ₹509.00 (2026-02-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 59.3% from ₹306.30 (2025-11-14) to ₹487.80 (2026-08-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 10.8%, 9.0%, 7.9%, 10.1%, 7.9%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 61.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.2% from the peak ₹487.80 (2026-08-20) to the low ₹404.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.2% against the Nifty 500's 7.4% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-20 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹404.10 (2026-10-01) is -2.9% against the first ₹416.00 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹456.05 (2026-09-24) is 6.5% below the peak ₹487.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹464.40 (2026-11-12) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹410.55 on 2026-12-03, 2.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 91.7% of the 50-day average before the handle | ❌ **fail** |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹410.55 against the base's midpoint ₹445.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹410.55 against the 10-week average ₹419.61 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 11.6% from the pivot ₹464.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Right side of the W forming for 17 sessions; pivot ₹464.00 is 9.2% above the last close ₹424.80 | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹464.40 is 9.3% above the last close ₹424.80 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-13 | Second base forming for 79 sessions; pivot ₹487.80 is 14.8% above the last close ₹424.80 | no | clear uptrend, on top |
| Double bottom | 2026-02-27 | Breakout on 2026-08-03 over the pivot ₹446.80 on volume +93.9% vs normal; last close ₹424.80, -4.9% from the pivot | no | upper half, above 10wk |
| Flat base | 2026-07-02 | Breakout on 2026-08-03 over the pivot ₹446.80 on volume +93.9% vs normal; last close ₹424.80, -4.9% from the pivot | no | clear uptrend, flat length |
| Double bottom | 2026-07-02 | Breakout on 2026-07-31 over the pivot ₹430.45 on volume +132.8% vs normal; last close ₹424.80, -1.3% from the pivot | no | clear uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
