# CHOICEIN — Choice International Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 81 sessions; pivot ₹799.00 is 3.7% above the last close ₹770.65.** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/CHOICEIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -3.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹770.65 | ₹860.50 | ₹568.70 | 10.4% | ₹738.21 | ₹752.59 | 583,974 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹854.30 | 2026-08-11 | ₹854.30 |
| 1st bottom | 2026-09-17 | ₹721.60 |
| middle of the W | 2026-09-28 | ₹799.00 |
| 2nd bottom -2.1% | 2026-10-01 | ₹706.75 |
| Pivot | 2026-09-28 | ₹799.00 |
| Last close | 2026-12-07 | ₹770.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.7% under the year's high ₹860.50 (2026-01-05); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 50.2% from ₹568.70 (2026-03-23) to ₹854.30 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 5.9%); ranges 5.7%, 4.7%, 4.8%, 6.7%, 2.7%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 74.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.3% from the peak ₹854.30 (2026-08-11) to the low ₹706.75 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.3% against the Nifty 500's 7.7% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-08-11 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹706.75 (2026-10-01) is -2.1% against the first ₹721.60 (2026-09-17) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹799.00 (2026-09-28) is 6.5% below the peak ₹854.30 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹799.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-09 | Second base forming for 104 sessions; pivot ₹854.30 is 10.9% above the last close ₹770.65 | no | clear uptrend, short advance |
| Base on top of base | 2026-11-02 | Breakout on 2026-11-27 over the pivot ₹765.90 on volume +187.8% vs normal; last close ₹770.65, +0.6% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Double bottom | 2026-09-28 | Breakout on 2026-11-02 over the pivot ₹746.70 on volume +185.8% vs normal; last close ₹770.65, +3.2% from the pivot | no | vs market, base length, second bottom |
| Flat base | 2026-04-21 | Breakout on 2026-06-29 over the pivot ₹739.95 on volume +234.2% vs normal; last close ₹770.65, +4.1% from the pivot | no | clear uptrend |
| Double bottom | 2026-04-21 | Breakout on 2026-06-15 over the pivot ₹696.00 on volume +101.1% vs normal; last close ₹770.65, +10.7% from the pivot | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |
| Base on top of base | 2025-08-19 | Breakout on 2026-01-02 over the pivot ₹846.00 on volume +1.2% vs normal; last close ₹770.65, -8.9% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
