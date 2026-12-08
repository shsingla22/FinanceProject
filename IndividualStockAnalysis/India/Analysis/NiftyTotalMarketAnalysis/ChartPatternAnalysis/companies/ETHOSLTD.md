# ETHOSLTD — Ethos Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 87 sessions; pivot ₹2,945.90 is 6.0% above the last close ₹2,778.20.** Does not qualify — fails clear uptrend, vs market, second bottom, shakeout, upper half, no wedge.

![weekly chart with the general market](../charts/ETHOSLTD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -6.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,778.20 | ₹3,217.70 | ₹1,919.40 | 13.7% | ₹2,672.43 | ₹2,609.45 | 51,179 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,090.40 | 2026-08-03 | ₹3,090.40 |
| 1st bottom | 2026-08-17 | ₹2,666.00 |
| middle of the W | 2026-08-18 | ₹3,062.70 |
| 2nd bottom -5.5% | 2026-09-16 | ₹2,520.00 |
| Pivot | 2026-11-19 | ₹2,945.90 |
| Last close | 2026-12-07 | ₹2,778.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.8% under the year's high ₹3,245.90 (2025-11-27); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.0% from ₹1,919.40 (2026-03-16) to ₹3,090.40 (2026-08-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 12.6%, 8.6%, 10.0%, 5.7%, 2.5%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 28.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-13) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.5% from the peak ₹3,090.40 (2026-08-03) to the low ₹2,520.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 5.6% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.1 months, 2026-08-03 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,520.00 (2026-09-16) is -5.5% against the first ₹2,666.00 (2026-08-17) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,062.70 (2026-08-18) is 0.9% below the peak ₹3,090.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹2,945.90 (2026-11-19) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 12 sessions (2.4 weeks) from 2026-11-19 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹2,652.50 on 2026-11-25, 0.3% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 65.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹2,652.50 against the base's midpoint ₹2,805.20 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹2,652.50 against the 10-week average ₹2,621.22 that day | ✅ pass |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.0% from the pivot ₹2,945.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-22 | Breakout on 2026-08-03 over the pivot ₹2,846.00 on volume +4565.2% vs normal; last close ₹2,778.20, -2.4% from the pivot | no | clear uptrend, on top, market new lows |
| Base on top of base | 2026-07-13 | Breakout on 2026-08-03 over the pivot ₹2,719.70 on volume +4565.2% vs normal; last close ₹2,778.20, +2.2% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-04-23 | Breakout on 2026-07-13 over the pivot ₹2,555.60 on volume +218.5% vs normal; last close ₹2,778.20, +8.7% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half |
| Flat base | 2026-05-25 | Breakout on 2026-07-13 over the pivot ₹2,555.60 on volume +218.5% vs normal; last close ₹2,778.20, +8.7% from the pivot | no | clear uptrend |
| Cup with handle | 2026-02-05 | Breakout on 2026-04-22 over the pivot ₹2,547.80 on volume +980.5% vs normal; last close ₹2,778.20, +9.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
