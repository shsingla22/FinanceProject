# NUCLEUS — NUCLEUS SOFTWARE EXPORTS

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 72 sessions; pivot ₹673.95 is 8.1% above the last close ₹623.45.** Does not qualify — fails clear uptrend, prior uptrend, second bottom, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/NUCLEUS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,221). It ranks 1,221 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -32.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹623.45 | ₹999.85 | ₹591.05 | 37.6% | ₹632.53 | ₹697.39 | 14,959 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹758.90 | 2026-08-24 | ₹758.90 |
| 1st bottom | 2026-10-08 | ₹609.30 |
| middle of the W | 2026-10-16 | ₹695.00 |
| 2nd bottom +3.0% | 2026-10-23 | ₹627.30 |
| Pivot | 2026-10-27 | ₹673.95 |
| Last close | 2026-12-07 | ₹623.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.0% under the year's high ₹1,084.80 (2025-09-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.3% from ₹682.00 (2026-07-31) to ₹758.90 (2026-08-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 6.0%, 3.6%, 4.6%, 4.1%, 4.5%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 59.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.7% from the peak ₹758.90 (2026-08-24) to the low ₹609.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.7% against the Nifty 500's 8.5% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.4 months, 2026-08-24 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹627.30 (2026-10-23) is +3.0% against the first ₹609.30 (2026-10-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹695.00 (2026-10-16) is 8.4% below the peak ₹758.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹673.95 (2026-10-27) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 29 sessions (5.8 weeks) from 2026-10-27 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹591.05 on 2026-12-04, 8.9% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 29.4% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹591.05 against the base's midpoint ₹684.10 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹591.05 against the 10-week average ₹634.88 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.3% from the pivot ₹673.95 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-10-16 | Right side of the W forming for 35 sessions; pivot ₹646.05 is 3.6% above the last close ₹623.45 | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk |
| Flat base | 2026-10-16 | Flat base forming for 35 sessions; pivot ₹695.00 is 11.5% above the last close ₹623.45 | no | clear uptrend, prior uptrend, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
