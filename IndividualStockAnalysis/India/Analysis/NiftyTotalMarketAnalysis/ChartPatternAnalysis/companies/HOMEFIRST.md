# HOMEFIRST — Home First Finance Company India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 53 sessions; pivot ₹1,128.30 is 18.8% above the last close ₹949.40.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/HOMEFIRST.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -14.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹949.40 | ₹1,317.70 | ₹893.70 | 28.0% | ₹1,038.98 | ₹1,124.40 | 221,966 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,273.90 | 2026-09-21 | ₹1,273.90 |
| 1st bottom | 2026-10-23 | ₹981.10 |
| middle of the W | 2026-10-30 | ₹1,128.30 |
| 2nd bottom -4.0% | 2026-12-07 | ₹942.25 |
| Pivot | 2026-10-30 | ₹1,128.30 |
| Last close | 2026-12-07 | ₹949.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.3% under the year's high ₹1,317.70 (2026-01-27); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.5% from ₹893.70 (2026-03-30) to ₹1,273.90 (2026-09-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.0% from the peak ₹1,273.90 (2026-09-21) to the low ₹942.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.0% against the Nifty 500's 6.6% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-21 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹942.25 (2026-12-07) is -4.0% against the first ₹981.10 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,128.30 (2026-10-30) is 11.4% below the peak ₹1,273.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,128.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-30 | Flat base forming for 26 sessions; pivot ₹1,128.30 is 18.8% above the last close ₹949.40 | no | clear uptrend, prior uptrend, flat depth, sideways |
| Double bottom | 2026-07-20 | Breakout on 2026-09-07 over the pivot ₹1,220.00 on volume +58.0% vs normal; last close ₹949.40, -22.2% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Cup with handle | 2026-02-25 | Breakout on 2026-07-13 over the pivot ₹1,241.20 on volume +69.3% vs normal; last close ₹949.40, -23.5% from the pivot — since fallen below the base's last low | no | clear uptrend, shakeout, no wedge |
| Cup with handle | 2026-05-06 | Breakout on 2026-07-13 over the pivot ₹1,241.20 on volume +69.3% vs normal; last close ₹949.40, -23.5% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, no wedge |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-13 over the pivot ₹1,241.20 on volume +69.3% vs normal; last close ₹949.40, -23.5% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-05-06 | Breakout on 2026-06-16 over the pivot ₹1,134.10 on volume -37.3% vs normal; last close ₹949.40, -16.3% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Flat base | 2025-11-20 | Breakout on 2026-01-27 over the pivot ₹1,249.80 on volume +2551.3% vs normal; last close ₹949.40, -24.0% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
