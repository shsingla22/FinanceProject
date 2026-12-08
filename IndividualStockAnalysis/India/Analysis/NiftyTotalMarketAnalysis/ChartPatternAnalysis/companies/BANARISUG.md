# BANARISUG — BANNARI AMMAN SUGARS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 37 sessions; pivot ₹3,508.80 is 12.8% above the last close ₹3,110.90.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length.

![weekly chart with the general market](../charts/BANARISUG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 898). It ranks 898 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,110.90 | ₹4,338.00 | ₹3,061.30 | 28.3% | ₹3,168.94 | ₹3,425.13 | 1,088 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,562.90 | 2026-10-14 | ₹3,562.90 |
| 1st bottom | 2026-10-27 | ₹3,116.20 |
| middle of the W | 2026-11-04 | ₹3,508.80 |
| 2nd bottom -1.8% | 2026-11-09 | ₹3,061.30 |
| Pivot | 2026-11-04 | ₹3,508.80 |
| Last close | 2026-12-07 | ₹3,110.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.9% under the year's high ₹4,338.00 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.5% from ₹3,196.50 (2026-09-16) to ₹3,562.90 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 1.9%; the stock's usual weekly range 3.1%); ranges 4.6%, 4.2%, 5.3%, 3.1%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.1% from the peak ₹3,562.90 (2026-10-14) to the low ₹3,061.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.1% against the Nifty 500's 3.8% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹3,061.30 (2026-11-09) is -1.8% against the first ₹3,116.20 (2026-10-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,508.80 (2026-11-04) is 1.5% below the peak ₹3,562.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹3,508.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-14 | Flat base forming for 37 sessions; pivot ₹3,562.90 is 14.5% above the last close ₹3,110.90 | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-08-20 | Second base forming for 74 sessions; pivot ₹4,338.00 is 39.4% above the last close ₹3,110.90 | no | clear uptrend, prior uptrend, short advance, on top |
| Double bottom | 2026-03-04 | Breakout on 2026-08-20 over the pivot ₹3,799.20 on volume +13023.5% vs normal; last close ₹3,110.90, -18.1% from the pivot | no | clear uptrend, prior uptrend, second bottom |
| Flat base | 2026-06-15 | Breakout on 2026-08-20 over the pivot ₹3,721.00 on volume +13023.5% vs normal; last close ₹3,110.90, -16.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-04-30 | Breakout on 2026-08-20 over the pivot ₹3,799.20 on volume +13023.5% vs normal; last close ₹3,110.90, -18.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, on top, market new lows |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-18 over the pivot ₹3,543.10 on volume +146.2% vs normal; last close ₹3,110.90, -12.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-06-15 | Breakout on 2026-08-18 over the pivot ₹3,543.10 on volume +146.2% vs normal; last close ₹3,110.90, -12.2% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |
| Double bottom | 2026-02-06 | Breakout on 2026-04-30 over the pivot ₹3,711.00 on volume +282.2% vs normal; last close ₹3,110.90, -16.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
