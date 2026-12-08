# SUNFLAG — SUNFLAG IRON AND STEEL CO

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 42 sessions; pivot ₹422.50 is 9.6% above the last close ₹385.45.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/SUNFLAG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 684). Its size segment is the Nifty Microcap 250. Over the last year: the stock +52.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹385.45 | ₹479.10 | ₹192.15 | 19.6% | ₹394.66 | ₹373.25 | 465,522 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹479.10 | 2026-10-07 | ₹479.10 |
| 1st bottom | 2026-10-23 | ₹366.25 |
| middle of the W | 2026-10-28 | ₹422.50 |
| 2nd bottom -3.9% | 2026-11-25 | ₹352.00 |
| Pivot | 2026-10-28 | ₹422.50 |
| Last close | 2026-12-07 | ₹385.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 149.3% from ₹192.15 (2026-03-30) to ₹479.10 (2026-10-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 6.6%, 10.8%, 5.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 55.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.5% from the peak ₹479.10 (2026-10-07) to the low ₹352.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.5% against the Nifty 500's 3.8% over the same weeks: 7.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-07 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹352.00 (2026-11-25) is -3.9% against the first ₹366.25 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹422.50 (2026-10-28) is 11.8% below the peak ₹479.10 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹422.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-07 | Second base forming for 42 sessions; pivot ₹479.10 is 24.3% above the last close ₹385.45 | no | short advance, on top |
| Double bottom | 2026-05-07 | Breakout on 2026-09-28 over the pivot ₹427.20 on volume +1539.6% vs normal; last close ₹385.45, -9.8% from the pivot | no | clear uptrend, vs market |
| Cup with handle | 2026-06-05 | Breakout on 2026-09-24 over the pivot ₹394.40 on volume +610.3% vs normal; last close ₹385.45, -2.3% from the pivot | no | vs market, handle length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-05 | Breakout on 2026-09-24 over the pivot ₹394.40 on volume +610.3% vs normal; last close ₹385.45, -2.3% from the pivot | no | vs market |
| Base on top of base | 2026-08-06 | Breakout on 2026-09-24 over the pivot ₹394.40 on volume +610.3% vs normal; last close ₹385.45, -2.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |
| Flat base | 2026-07-02 | Breakout on 2026-08-06 over the pivot ₹379.30 on volume +196.0% vs normal; last close ₹385.45, +1.6% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
