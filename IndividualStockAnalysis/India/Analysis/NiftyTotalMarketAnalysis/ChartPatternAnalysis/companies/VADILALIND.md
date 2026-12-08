# VADILALIND — VADILAL INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 79 sessions; pivot ₹8,020.00 is 10.8% above the last close ₹7,241.00.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/VADILALIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 804). It ranks 804 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +34.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,241.00 | ₹8,447.00 | ₹3,996.00 | 14.3% | ₹7,124.15 | ₹6,835.83 | 9,885 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹8,447.00 | 2026-08-13 | ₹8,447.00 |
| 1st bottom | 2026-08-17 | ₹7,072.00 |
| middle of the W | 2026-08-28 | ₹8,020.00 |
| 2nd bottom -4.6% | 2026-09-15 | ₹6,745.00 |
| Pivot | 2026-08-28 | ₹8,020.00 |
| Last close | 2026-12-07 | ₹7,241.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 111.4% from ₹3,996.00 (2026-01-27) to ₹8,447.00 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 8.8%, 6.3%, 3.6%, 2.7%, 14.1%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 14.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.1% from the peak ₹8,447.00 (2026-08-13) to the low ₹6,745.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.1% against the Nifty 500's 5.0% over the same weeks: 4.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-13 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹6,745.00 (2026-09-15) is -4.6% against the first ₹7,072.00 (2026-08-17) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹8,020.00 (2026-08-28) is 5.1% below the peak ₹8,447.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹8,020.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-22 | Flat base forming for 52 sessions; pivot ₹8,050.00 is 11.2% above the last close ₹7,241.00 | no | flat depth |
| Base on top of base | 2026-07-14 | Breakout on 2026-07-29 over the pivot ₹6,997.00 on volume +81.4% vs normal; last close ₹7,241.00, +3.5% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Double bottom | 2025-12-04 | Breakout on 2026-06-04 over the pivot ₹5,429.50 on volume +84.0% vs normal; last close ₹7,241.00, +33.4% from the pivot | no | clear uptrend, vs market, second bottom |
| Double bottom | 2026-02-12 | Breakout on 2026-06-01 over the pivot ₹4,888.40 on volume +839.0% vs normal; last close ₹7,241.00, +48.1% from the pivot | no | clear uptrend |
| Flat base | 2026-04-27 | Breakout on 2026-06-01 over the pivot ₹5,200.00 on volume +839.0% vs normal; last close ₹7,241.00, +39.3% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
