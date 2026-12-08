# CARBORUNIV — Carborundum Universal Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 50 sessions; pivot ₹1,204.80 is 18.5% above the last close ₹1,016.80.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/CARBORUNIV.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +15.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,016.80 | ₹1,368.90 | ₹735.20 | 25.7% | ₹1,051.57 | ₹1,096.06 | 430,562 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,368.90 | 2026-09-24 | ₹1,368.90 |
| 1st bottom | 2026-10-23 | ₹987.30 |
| middle of the W | 2026-10-26 | ₹1,204.80 |
| 2nd bottom -2.3% | 2026-11-26 | ₹964.90 |
| Pivot | 2026-10-26 | ₹1,204.80 |
| Last close | 2026-12-07 | ₹1,016.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 86.2% from ₹735.20 (2026-03-23) to ₹1,368.90 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 5.9%, 14.0%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 20.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.5% from the peak ₹1,368.90 (2026-09-24) to the low ₹964.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.5% against the Nifty 500's 5.2% over the same weeks: 5.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹964.90 (2026-11-26) is -2.3% against the first ₹987.30 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,204.80 (2026-10-26) is 12.0% below the peak ₹1,368.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,204.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-18 | Second base forming for 118 sessions; pivot ₹1,368.90 is 34.6% above the last close ₹1,016.80 | no | clear uptrend, on top |
| Flat base | 2026-08-21 | Breakout on 2026-09-23 over the pivot ₹1,239.80 on volume +115.8% vs normal; last close ₹1,016.80, -18.0% from the pivot — since fallen below the base's last low | no | flat length, flat depth |
| Double bottom | 2026-06-19 | Breakout on 2026-09-22 over the pivot ₹1,207.00 on volume +258.0% vs normal; last close ₹1,016.80, -15.8% from the pivot | no | vs market |
| Flat base | 2026-05-18 | Breakout on 2026-06-18 over the pivot ₹1,166.40 on volume +610.3% vs normal; last close ₹1,016.80, -12.8% from the pivot | no | clear uptrend, flat length |
| Double bottom | 2026-05-18 | Breakout on 2026-06-17 over the pivot ₹1,082.00 on volume +78.9% vs normal; last close ₹1,016.80, -6.0% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-02-20 | Breakout on 2026-04-02 over the pivot ₹810.00 on volume +247.1% vs normal; last close ₹1,016.80, +25.5% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
