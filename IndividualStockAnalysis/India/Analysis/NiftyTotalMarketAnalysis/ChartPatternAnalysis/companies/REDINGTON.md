# REDINGTON — Redington Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹378.95 is 16.7% above the last close ₹324.80.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/REDINGTON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +15.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹324.80 | ₹419.50 | ₹191.31 | 22.6% | ₹343.76 | ₹323.73 | 4,266,636 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹419.50 | 2026-09-23 | ₹419.50 |
| 1st bottom | 2026-11-02 | ₹315.00 |
| middle of the W | 2026-11-05 | ₹378.95 |
| 2nd bottom -2.4% | 2026-12-04 | ₹307.50 |
| Pivot | 2026-11-05 | ₹378.95 |
| Last close | 2026-12-07 | ₹324.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.3% from ₹191.31 (2026-04-02) to ₹419.50 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.7%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 51.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.7% from the peak ₹419.50 (2026-09-23) to the low ₹307.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.7% against the Nifty 500's 6.6% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹307.50 (2026-12-04) is -2.4% against the first ₹315.00 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹378.95 (2026-11-05) is 9.7% below the peak ₹419.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹378.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹378.95 is 16.7% above the last close ₹324.80 | no | flat length, flat depth |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-24 over the pivot ₹364.50 on volume +41.9% vs normal; last close ₹324.80, -10.9% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Double bottom | 2026-06-25 | Breakout on 2026-07-30 over the pivot ₹288.20 on volume +1005.5% vs normal; last close ₹324.80, +12.7% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-06-25 | Breakout on 2026-07-30 over the pivot ₹291.17 on volume +1005.5% vs normal; last close ₹324.80, +11.5% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-06-04 | Breakout on 2026-06-18 over the pivot ₹254.90 on volume +769.1% vs normal; last close ₹324.80, +27.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-04-17 | Breakout on 2026-06-04 over the pivot ₹244.00 on volume +2.2% vs normal; last close ₹324.80, +33.1% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-04-17 | Breakout on 2026-06-01 over the pivot ₹226.45 on volume +731.6% vs normal; last close ₹324.80, +43.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
