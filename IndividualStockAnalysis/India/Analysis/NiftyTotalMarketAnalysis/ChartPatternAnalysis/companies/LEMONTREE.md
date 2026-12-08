# LEMONTREE — Lemon Tree Hotels Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 202 sessions; pivot ₹129.99 is 3.9% above the last close ₹125.07.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, no wedge.

![weekly chart with the general market](../charts/LEMONTREE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -23.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹125.07 | ₹167.87 | ₹99.61 | 25.5% | ₹118.26 | ₹113.15 | 4,894,875 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹135.40 | 2026-02-11 | ₹135.40 |
| 1st bottom | 2026-03-16 | ₹99.61 |
| middle of the W | 2026-04-21 | ₹128.38 |
| 2nd bottom +1.3% | 2026-09-16 | ₹100.88 |
| Pivot | 2026-11-25 | ₹129.99 |
| Last close | 2026-12-07 | ₹125.07 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.1% under the year's high ₹180.68 (2025-09-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.2% from ₹117.51 (2025-03-03) to ₹135.40 (2026-02-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 9.3%, 7.7%, 5.0%, 5.7%, 5.0%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 37.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-01, 2026-10-30, 2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.4% from the peak ₹135.40 (2026-02-11) to the low ₹99.61 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.4% against the Nifty 500's 10.1% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.8 months, 2026-02-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹100.88 (2026-09-16) is +1.3% against the first ₹99.61 (2026-03-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹128.38 (2026-04-21) is 5.2% below the peak ₹135.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹129.99 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹122.94 on 2026-11-26, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 56.7% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹122.94 against the base's midpoint ₹117.50 | ✅ pass |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹122.94 against the 10-week average ₹114.71 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 5.4% from the pivot ₹129.99 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-20 | Second base forming for 11 sessions; pivot ₹129.99 is 3.9% above the last close ₹125.07 | no | clear uptrend, prior uptrend, second length, market new lows |
| Base on top of base | 2026-11-06 | Breakout on 2026-11-20 over the pivot ₹125.60 on volume +51.1% vs normal; last close ₹125.07, -0.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-07-07 | Breakout on 2026-11-06 over the pivot ₹115.68 on volume +77.6% vs normal; last close ₹125.07, +8.1% from the pivot | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
