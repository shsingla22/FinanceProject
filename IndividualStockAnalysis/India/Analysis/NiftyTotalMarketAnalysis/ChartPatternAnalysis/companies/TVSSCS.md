# TVSSCS — TVS Supply Chain Solutions Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-18 over the pivot ₹133.66 on volume +50.1% vs normal; last close ₹124.47, -6.9% from the pivot.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/TVSSCS.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +13.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹124.47 | ₹149.90 | ₹90.32 | 17.0% | ₹121.10 | ₹127.63 | 1,815,149 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹141.00 | 2026-08-24 | ₹141.00 |
| 1st bottom | 2026-08-27 | ₹129.50 |
| middle of the W | 2026-08-28 | ₹133.66 |
| 2nd bottom -5.0% | 2026-09-10 | ₹123.00 |
| Pivot | 2026-08-28 | ₹133.66 |
| Breakout | 2026-09-18 | ₹133.85 |
| Last close | 2026-12-07 | ₹124.47 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.8% under the year's high ₹146.50 (2026-07-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 56.1% from ₹90.32 (2026-03-30) to ₹141.00 (2026-08-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 9.4%, 10.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-04) traded 22.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 12.8% from the peak ₹141.00 (2026-08-24) to the low ₹123.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 12.8% against the Nifty 500's 2.8% over the same weeks: 4.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.8 months, 2026-08-24 to 2026-09-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹123.00 (2026-09-10) is -5.0% against the first ₹129.50 (2026-08-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹133.66 (2026-08-28) is 5.2% below the peak ₹141.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹133.66 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +50.1% against the 50-day average on 2026-09-18 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹133.85, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-13 | Breakout on 2026-06-05 over the pivot ₹127.50 on volume +763.8% vs normal; last close ₹124.47, -2.4% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk, no wedge |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹126.85 on volume +763.8% vs normal; last close ₹124.47, -1.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹126.85 on volume +763.8% vs normal; last close ₹124.47, -1.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-05-08 | Breakout on 2026-06-05 over the pivot ₹127.50 on volume +763.8% vs normal; last close ₹124.47, -2.4% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
