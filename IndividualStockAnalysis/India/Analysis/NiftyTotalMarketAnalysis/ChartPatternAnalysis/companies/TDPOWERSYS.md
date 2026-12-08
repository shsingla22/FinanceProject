# TDPOWERSYS — TD Power Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-11 over the pivot ₹793.50 on volume +56.9% vs normal; last close ₹682.25, -14.0% from the pivot.** Does not qualify — fails depth, vs market, base length, second bottom.

![weekly chart with the general market](../charts/TDPOWERSYS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +72.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹682.25 | ₹856.10 | ₹301.20 | 20.3% | ₹673.28 | ₹670.29 | 5,973,112 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹798.85 | 2026-08-18 | ₹798.85 |
| 1st bottom | 2026-08-20 | ₹747.70 |
| middle of the W | 2026-08-24 | ₹793.50 |
| 2nd bottom -4.1% | 2026-09-03 | ₹717.20 |
| Pivot | 2026-08-24 | ₹793.50 |
| Breakout | 2026-09-11 | ₹804.90 |
| Last close | 2026-12-07 | ₹682.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 242.7% from ₹233.12 (2025-08-08) to ₹798.85 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.2%; the stock's usual weekly range 10.4%); ranges 10.2%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 75.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.2% from the peak ₹798.85 (2026-08-18) to the low ₹717.20 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.2% against the Nifty 500's 1.6% over the same weeks: 6.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-08-18 to 2026-09-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹717.20 (2026-09-03) is -4.1% against the first ₹747.70 (2026-08-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹793.50 (2026-08-24) is 0.7% below the peak ₹798.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹793.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +56.9% against the 50-day average on 2026-09-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹804.90, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-18 | Breakout on 2026-09-11 over the pivot ₹798.85 on volume +56.9% vs normal; last close ₹682.25, -14.6% from the pivot — since fallen below the base's last low | no | flat length |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-16 over the pivot ₹482.85 on volume +81.8% vs normal; last close ₹682.25, +41.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend |
| Flat base | 2025-12-22 | Breakout on 2026-02-03 over the pivot ₹383.98 on volume +251.7% vs normal; last close ₹682.25, +77.7% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
