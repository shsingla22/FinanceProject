# MANINDS — MAN INDUSTRIES (I) LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 49 sessions; pivot ₹916.00 is 28.1% above the last close ₹714.80.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/MANINDS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 669). Its size segment is the Nifty Microcap 250. Over the last year: the stock +56.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹714.80 | ₹1,039.70 | ₹302.05 | 31.2% | ₹767.46 | ₹693.70 | 695,288 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,039.70 | 2026-09-25 | ₹1,039.70 |
| 1st bottom | 2026-11-02 | ₹697.05 |
| middle of the W | 2026-11-12 | ₹916.00 |
| 2nd bottom -2.0% | 2026-11-27 | ₹682.90 |
| Pivot | 2026-11-12 | ₹916.00 |
| Last close | 2026-12-07 | ₹714.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 244.2% from ₹302.05 (2026-02-02) to ₹1,039.70 (2026-09-25) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 6.7%; the stock's usual weekly range 11.1%); ranges 10.0%, 12.1%, 2.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.3% from the peak ₹1,039.70 (2026-09-25) to the low ₹682.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.3% against the Nifty 500's 5.2% over the same weeks: 6.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-25 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹682.90 (2026-11-27) is -2.0% against the first ₹697.05 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹916.00 (2026-11-12) is 11.9% below the peak ₹1,039.70 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹916.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-18 | Breakout on 2026-08-18 over the pivot ₹638.70 on volume +30.2% vs normal; last close ₹714.80, +11.9% from the pivot | no | flat depth, breakout volume |
| Flat base | 2026-04-27 | Breakout on 2026-05-20 over the pivot ₹575.00 on volume +194.1% vs normal; last close ₹714.80, +24.3% from the pivot | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
