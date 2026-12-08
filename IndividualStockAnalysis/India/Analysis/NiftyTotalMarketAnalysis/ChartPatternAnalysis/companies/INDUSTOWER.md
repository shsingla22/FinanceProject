# INDUSTOWER — Indus Towers Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 132 sessions; pivot ₹402.50 is 5.1% above the last close ₹382.85.** Does not qualify — fails vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/INDUSTOWER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -3.5%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹382.85 | ₹481.50 | ₹355.55 | 20.5% | ₹382.40 | ₹391.67 | 4,426,329 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹449.40 | 2026-05-29 | ₹449.40 |
| 1st bottom | 2026-07-07 | ₹375.05 |
| middle of the W | 2026-07-16 | ₹414.90 |
| 2nd bottom -1.0% | 2026-07-31 | ₹371.40 |
| Pivot | 2026-11-16 | ₹402.50 |
| Last close | 2026-12-07 | ₹382.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.7% under the year's high ₹481.50 (2026-02-19); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.8% from ₹312.55 (2025-09-03) to ₹449.40 (2026-05-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.4%); ranges 5.6%, 5.9%, 5.2%, 3.3%, 4.2%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 54.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.4% from the peak ₹449.40 (2026-05-29) to the low ₹371.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.4% against the Nifty 500's 2.4% over the same weeks: 7.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.3 months, 2026-05-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹371.40 (2026-07-31) is -1.0% against the first ₹375.05 (2026-07-07) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹414.90 (2026-07-16) is 7.7% below the peak ₹449.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹402.50 (2026-11-16) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹370.65 on 2026-12-04, 4.1% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹370.65 against the base's midpoint ₹410.40 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹370.65 against the 10-week average ₹381.74 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 7.9% from the pivot ₹402.50 (a big base: up to 15.0% allowed) | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-16 | Right side of the W forming for 99 sessions; pivot ₹402.50 is 5.1% above the last close ₹382.85 | no | clear uptrend, vs market, second bottom, upper half, above 10wk |
| Flat base | 2026-07-16 | Flat base forming for 99 sessions; pivot ₹414.90 is 8.4% above the last close ₹382.85 | no | clear uptrend |
| Cup with handle | 2026-01-09 | Breakout on 2026-02-09 over the pivot ₹452.00 on volume -9.0% vs normal; last close ₹382.85, -15.3% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-01-09 | Breakout on 2026-02-09 over the pivot ₹454.95 on volume -9.0% vs normal; last close ₹382.85, -15.8% from the pivot — since fallen below the base's last low | no | flat length, breakout volume |
| Base on top of base | 2025-12-05 | Breakout on 2025-12-24 over the pivot ₹421.95 on volume +15.5% vs normal; last close ₹382.85, -9.3% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
