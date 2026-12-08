# LLOYDSENGG — Lloyds Engineering Works Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 46 sessions; pivot ₹91.71 is 12.4% above the last close ₹81.57.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/LLOYDSENGG.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +56.7%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹81.57 | ₹104.20 | ₹37.40 | 21.7% | ₹86.04 | ₹85.75 | 11,206,752 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹104.20 | 2026-09-30 | ₹104.20 |
| 1st bottom | 2026-11-04 | ₹79.00 |
| middle of the W | 2026-11-13 | ₹91.71 |
| 2nd bottom -1.5% | 2026-11-27 | ₹77.81 |
| Pivot | 2026-11-13 | ₹91.71 |
| Last close | 2026-12-07 | ₹81.57 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 178.6% from ₹37.40 (2026-03-30) to ₹104.20 (2026-09-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 9.8%, 6.6%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.3% from the peak ₹104.20 (2026-09-30) to the low ₹77.81 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.3% against the Nifty 500's 3.8% over the same weeks: 6.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-09-30 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹77.81 (2026-11-27) is -1.5% against the first ₹79.00 (2026-11-04) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹91.71 (2026-11-13) is 12.0% below the peak ₹104.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹91.71 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹91.71 is 12.4% above the last close ₹81.57 | no | clear uptrend, flat length, flat depth |
| Flat base | 2026-07-13 | Breakout on 2026-08-07 over the pivot ₹95.10 on volume +245.0% vs normal; last close ₹81.57, -14.2% from the pivot — since fallen below the base's last low | no | flat length |
| High tight flag | 2026-05-27 | Breakout on 2026-06-16 over the pivot ₹79.40 on volume +886.0% vs normal; last close ₹81.57, +2.7% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
