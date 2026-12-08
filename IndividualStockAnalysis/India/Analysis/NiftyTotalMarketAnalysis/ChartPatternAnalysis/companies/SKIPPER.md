# SKIPPER — Skipper Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 62 sessions; pivot ₹580.00 is 12.7% above the last close ₹514.80.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/SKIPPER.png)

**The market around it.** It ranks 754 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +8.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹514.80 | ₹616.80 | ₹327.05 | 16.5% | ₹508.70 | ₹531.18 | 568,871 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹616.80 | 2026-09-07 | ₹616.80 |
| 1st bottom | 2026-09-17 | ₹513.00 |
| middle of the W | 2026-09-23 | ₹580.00 |
| 2nd bottom -0.2% | 2026-10-09 | ₹512.00 |
| Pivot | 2026-09-23 | ₹580.00 |
| Last close | 2026-12-07 | ₹514.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 88.6% from ₹327.05 (2026-03-09) to ₹616.80 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 13.6%, 6.2%, 7.7%, 7.9%, 7.8%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 5.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 17.0% from the peak ₹616.80 (2026-09-07) to the low ₹512.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 17.0% against the Nifty 500's 6.7% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.0 months, 2026-09-07 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹512.00 (2026-10-09) is -0.2% against the first ₹513.00 (2026-09-17) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹580.00 (2026-09-23) is 6.0% below the peak ₹616.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹580.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹546.75 is 6.2% above the last close ₹514.80 | no | clear uptrend, flat length |
| Double bottom | 2026-07-06 | Breakout on 2026-08-24 over the pivot ₹574.50 on volume +315.8% vs normal; last close ₹514.80, -10.4% from the pivot | no | vs market, base length, second bottom |
| Double bottom | 2026-06-04 | Breakout on 2026-07-03 over the pivot ₹569.50 on volume -30.8% vs normal; last close ₹514.80, -9.6% from the pivot | no | clear uptrend, depth, vs market, base length, breakout volume |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-29 over the pivot ₹529.70 on volume +331.0% vs normal; last close ₹514.80, -2.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-01-02 | Breakout on 2026-04-17 over the pivot ₹410.00 on volume +193.3% vs normal; last close ₹514.80, +25.6% from the pivot | no | clear uptrend, vs market |
| Double bottom | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹369.70 on volume +2.3% vs normal; last close ₹514.80, +39.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
