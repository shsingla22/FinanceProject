# GRWRHITECH — Garware Hi-Tech Films Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹8,066.00 is 15.7% above the last close ₹6,968.50.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/GRWRHITECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +80.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹6,968.50 | ₹8,079.50 | ₹2,690.70 | 13.8% | ₹7,323.35 | ₹6,925.96 | 72,256 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹8,079.50 | 2026-11-11 | ₹8,079.50 |
| 1st bottom | 2026-11-16 | ₹7,305.50 |
| middle of the W | 2026-11-17 | ₹8,066.00 |
| 2nd bottom -5.4% | 2026-12-07 | ₹6,913.00 |
| Pivot | 2026-11-17 | ₹8,066.00 |
| Last close | 2026-12-07 | ₹6,968.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 200.3% from ₹2,690.70 (2026-01-21) to ₹8,079.50 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 89.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.4% from the peak ₹8,079.50 (2026-11-11) to the low ₹6,913.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.4% against the Nifty 500's 1.4% over the same weeks: 10.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹6,913.00 (2026-12-07) is -5.4% against the first ₹7,305.50 (2026-11-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹8,066.00 (2026-11-17) is 0.2% below the peak ₹8,079.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹8,066.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹8,079.50 is 15.9% above the last close ₹6,968.50 | no | flat length |
| Flat base | 2026-07-10 | Breakout on 2026-08-04 over the pivot ₹7,249.00 on volume +6.3% vs normal; last close ₹6,968.50, -3.9% from the pivot | no | flat length, breakout volume |
| Double bottom | 2025-05-30 | Breakout on 2026-02-04 over the pivot ₹4,275.00 on volume +1270.4% vs normal; last close ₹6,968.50, +63.0% from the pivot | no | clear uptrend, vs market, base length |
| Ascending base | 2025-08-21 | Breakout on 2026-02-02 over the pivot ₹3,168.00 on volume +221.8% vs normal; last close ₹6,968.50, +120.0% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
