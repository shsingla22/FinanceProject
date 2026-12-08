# SAPPHIRE — Sapphire Foods India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 18 sessions; pivot ₹214.78 is 4.2% above the last close ₹206.13.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart with the general market](../charts/SAPPHIRE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -16.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹206.13 | ₹265.40 | ₹139.91 | 22.3% | ₹202.92 | ₹202.37 | 591,325 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹221.42 | 2026-11-11 | ₹221.42 |
| 1st bottom | 2026-11-19 | ₹196.00 |
| middle of the W | 2026-12-02 | ₹214.78 |
| 2nd bottom +0.7% | 2026-12-04 | ₹197.41 |
| Pivot | 2026-12-02 | ₹214.78 |
| Last close | 2026-12-07 | ₹206.13 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.1% under the year's high ₹287.95 (2025-11-04) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.3% from ₹139.91 (2026-04-02) to ₹221.42 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 8.5%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 64.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.5% from the peak ₹221.42 (2026-11-11) to the low ₹196.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.5% against the Nifty 500's 1.0% over the same weeks: 11.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-11 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹197.41 (2026-12-04) is +0.7% against the first ₹196.00 (2026-11-19) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹214.78 (2026-12-02) is 3.0% below the peak ₹221.42 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹214.78 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹221.42 is 7.4% above the last close ₹206.13 | no | clear uptrend, flat length |
| Base on top of base | 2026-08-20 | Second base forming for 74 sessions; pivot ₹258.78 is 25.5% above the last close ₹206.13 | no | clear uptrend, short advance |
| Saucer with handle | 2026-01-01 | Breakout on 2026-08-20 over the pivot ₹240.27 on volume -7.5% vs normal; last close ₹206.13, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, saucer shallow, vs market, breakout volume |
| Base on top of base | 2026-06-22 | Breakout on 2026-08-07 over the pivot ₹205.10 on volume +1004.6% vs normal; last close ₹206.13, +0.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Ascending base | 2026-06-04 | Breakout on 2026-08-05 over the pivot ₹199.00 on volume +726.6% vs normal; last close ₹206.13, +3.6% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Double bottom | 2026-06-22 | Breakout on 2026-07-29 over the pivot ₹190.00 on volume +73.2% vs normal; last close ₹206.13, +8.5% from the pivot | no | clear uptrend, depth, vs market, base length |
| Flat base | 2026-05-26 | Breakout on 2026-06-19 over the pivot ₹187.06 on volume -47.7% vs normal; last close ₹206.13, +10.2% from the pivot | no | clear uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
