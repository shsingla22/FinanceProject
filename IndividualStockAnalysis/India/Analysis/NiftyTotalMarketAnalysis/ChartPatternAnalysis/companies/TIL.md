# TIL — TIL LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-18 over the pivot ₹255.30 on volume -87.3% vs normal; last close ₹229.56, -10.1% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, breakout volume.

![weekly chart with the general market](../charts/TIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,175). It ranks 1,175 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹229.56 | ₹300.20 | ₹161.25 | 23.5% | ₹215.04 | ₹221.68 | 71,840 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹271.94 | 2026-07-30 | ₹271.94 |
| 1st bottom | 2026-08-11 | ₹223.00 |
| middle of the W | 2026-08-24 | ₹255.30 |
| 2nd bottom +1.8% | 2026-09-02 | ₹227.10 |
| Pivot | 2026-08-24 | ₹255.30 |
| Breakout | 2026-09-18 | ₹257.51 |
| Last close | 2026-12-07 | ₹229.56 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.4% under the year's high ₹385.00 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.6% from ₹161.25 (2026-03-30) to ₹271.94 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 11.9%, 9.2%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 5.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.0% from the peak ₹271.94 (2026-07-30) to the low ₹223.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.0% against the Nifty 500's 0.5% over the same weeks: 35.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-07-30 to 2026-09-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹227.10 (2026-09-02) is +1.8% against the first ₹223.00 (2026-08-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹255.30 (2026-08-24) is 6.1% below the peak ₹271.94 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹255.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -87.3% against the 50-day average on 2026-09-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹257.51, +0.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-19 | Breakout on 2026-07-29 over the pivot ₹239.40 on volume +19535.4% vs normal; last close ₹229.56, -4.1% from the pivot | no | clear uptrend, vs market, upper half, no wedge, handle drop |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-29 over the pivot ₹239.40 on volume +19535.4% vs normal; last close ₹229.56, -4.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2026-06-22 | Breakout on 2026-07-28 over the pivot ₹232.34 on volume +424.8% vs normal; last close ₹229.56, -1.2% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, handle drop |
| Double bottom | 2026-06-22 | Breakout on 2026-07-28 over the pivot ₹232.34 on volume +424.8% vs normal; last close ₹229.56, -1.2% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Double bottom | 2026-04-15 | Breakout on 2026-06-18 over the pivot ₹205.00 on volume +330.7% vs normal; last close ₹229.56, +12.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
