# BANDHANBNK — Bandhan Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 100 sessions; pivot ₹193.00 is 21.5% above the last close ₹158.90.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/BANDHANBNK.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +5.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹158.90 | ₹220.76 | ₹134.25 | 28.0% | ₹162.48 | ₹179.53 | 11,281,837 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹220.76 | 2026-07-15 | ₹220.76 |
| 1st bottom | 2026-09-02 | ₹159.24 |
| middle of the W | 2026-09-23 | ₹193.00 |
| 2nd bottom -3.4% | 2026-10-09 | ₹153.79 |
| Pivot | 2026-09-23 | ₹193.00 |
| Last close | 2026-12-07 | ₹158.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 64.4% from ₹134.25 (2025-12-09) to ₹220.76 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 8.1%, 8.6%, 4.7%, 7.5%, 9.9%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.3% from the peak ₹220.76 (2026-07-15) to the low ₹153.79 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.3% against the Nifty 500's 9.2% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹153.79 (2026-10-09) is -3.4% against the first ₹159.24 (2026-09-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹193.00 (2026-09-23) is 12.6% below the peak ₹220.76 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹193.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹178.50 is 12.3% above the last close ₹158.90 | no | clear uptrend, flat length |
| Flat base | 2026-08-07 | Breakout on 2026-09-22 over the pivot ₹181.26 on volume +67.5% vs normal; last close ₹158.90, -12.3% from the pivot — since fallen below the base's last low | no | clear uptrend |
| Double bottom | 2026-06-16 | Breakout on 2026-07-15 over the pivot ₹214.22 on volume +124.1% vs normal; last close ₹158.90, -25.8% from the pivot | no | depth, vs market, base length, second bottom |
| Flat base | 2026-05-04 | Breakout on 2026-06-16 over the pivot ₹214.94 on volume +16.7% vs normal; last close ₹158.90, -26.1% from the pivot — since fallen below the base's last low | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
