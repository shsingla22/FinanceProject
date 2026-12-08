# TVSSRICHAK — TVS SRICHAKRA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 15 sessions; pivot ₹4,755.80 is 7.6% above the last close ₹4,418.90.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart with the general market](../charts/TVSSRICHAK.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 961). It ranks 961 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -6.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,418.90 | ₹5,760.00 | ₹3,185.00 | 23.3% | ₹4,361.62 | ₹4,351.75 | 13,403 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,928.60 | 2026-11-16 | ₹4,928.60 |
| 1st bottom | 2026-11-19 | ₹4,441.00 |
| middle of the W | 2026-11-23 | ₹4,755.80 |
| 2nd bottom -1.1% | 2026-12-07 | ₹4,391.10 |
| Pivot | 2026-11-23 | ₹4,755.80 |
| Last close | 2026-12-07 | ₹4,418.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.4% under the year's high ₹5,760.00 (2026-09-01) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.7% from ₹3,185.00 (2026-03-30) to ₹4,928.60 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 4.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.9% from the peak ₹4,928.60 (2026-11-16) to the low ₹4,391.10 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.9% against the Nifty 500's 1.4% over the same weeks: 7.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.7 months, 2026-11-16 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,391.10 (2026-12-07) is -1.1% against the first ₹4,441.00 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹4,755.80 (2026-11-23) is 3.5% below the peak ₹4,928.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹4,755.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹4,928.60 is 11.5% above the last close ₹4,418.90 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-31 | Second base forming for 67 sessions; pivot ₹5,760.00 is 30.3% above the last close ₹4,418.90 | no | clear uptrend, short advance |
| Double bottom | 2026-07-02 | Breakout on 2026-08-14 over the pivot ₹4,349.90 on volume +10225.8% vs normal; last close ₹4,418.90, +1.6% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Base on top of base | 2026-07-02 | Breakout on 2026-08-14 over the pivot ₹4,399.00 on volume +10225.8% vs normal; last close ₹4,418.90, +0.5% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-12 | Breakout on 2026-06-22 over the pivot ₹4,200.00 on volume +81.3% vs normal; last close ₹4,418.90, +5.2% from the pivot (another base of the same kind, from 2026-04-16, broke out the same day) | no | vs market, shakeout, no wedge |
| Flat base | 2026-04-16 | Breakout on 2026-06-22 over the pivot ₹4,200.00 on volume +81.3% vs normal; last close ₹4,418.90, +5.2% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
