# TARIL — Transformers And Rectifiers (India) Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 37 sessions; pivot ₹327.00 is 10.8% above the last close ₹295.20.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/TARIL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +11.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹295.20 | ₹372.00 | ₹224.05 | 20.6% | ₹303.21 | ₹307.42 | 5,103,892 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹360.80 | 2026-10-14 | ₹360.80 |
| 1st bottom | 2026-10-23 | ₹295.10 |
| middle of the W | 2026-11-05 | ₹327.00 |
| 2nd bottom -3.0% | 2026-11-25 | ₹286.25 |
| Pivot | 2026-11-05 | ₹327.00 |
| Last close | 2026-12-07 | ₹295.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 27.8% under the year's high ₹499.60 (2025-10-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.0% from ₹224.05 (2026-02-02) to ₹360.80 (2026-10-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 4.7%, 5.1%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.7% from the peak ₹360.80 (2026-10-14) to the low ₹286.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.7% against the Nifty 500's 3.8% over the same weeks: 5.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹286.25 (2026-11-25) is -3.0% against the first ₹295.10 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹327.00 (2026-11-05) is 9.4% below the peak ₹360.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹327.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-14 | Second base forming for 37 sessions; pivot ₹360.80 is 22.2% above the last close ₹295.20 | no | clear uptrend, short advance, market new lows |
| Double bottom | 2026-06-19 | Breakout on 2026-10-14 over the pivot ₹326.95 on volume +2256.3% vs normal; last close ₹295.20, -9.7% from the pivot | no | clear uptrend, vs market, second bottom |
| Flat base | 2026-08-31 | Breakout on 2026-10-14 over the pivot ₹326.95 on volume +2256.3% vs normal; last close ₹295.20, -9.7% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-08-31 | Breakout on 2026-10-13 over the pivot ₹298.60 on volume +158.3% vs normal; last close ₹295.20, -1.1% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
