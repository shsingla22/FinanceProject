# INDOCO — INDOCO REMEDIES LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 65 sessions; pivot ₹284.77 is 18.5% above the last close ₹240.33.** Does not qualify — fails clear uptrend, vs market.

![weekly chart with the general market](../charts/INDOCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,117). It ranks 1,117 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -6.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹240.33 | ₹287.80 | ₹162.19 | 16.5% | ₹230.93 | ₹235.06 | 1,421,037 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹287.80 | 2026-09-02 | ₹287.80 |
| 1st bottom | 2026-09-10 | ₹229.00 |
| middle of the W | 2026-09-29 | ₹284.77 |
| 2nd bottom -3.6% | 2026-10-13 | ₹220.70 |
| Pivot | 2026-09-29 | ₹284.77 |
| Last close | 2026-12-07 | ₹240.33 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.4% under the year's high ₹332.20 (2025-09-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 77.4% from ₹162.19 (2026-03-30) to ₹287.80 (2026-09-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 5.5%, 6.5%, 12.9%, 8.4%, 11.2%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 6.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.3% from the peak ₹287.80 (2026-09-02) to the low ₹220.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.3% against the Nifty 500's 7.0% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-09-02 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹220.70 (2026-10-13) is -3.6% against the first ₹229.00 (2026-09-10) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹284.77 (2026-09-29) is 1.1% below the peak ₹287.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹284.77 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-07 | Breakout on 2026-09-02 over the pivot ₹268.00 on volume +7804.9% vs normal; last close ₹240.33, -10.3% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-06-12 | Breakout on 2026-09-02 over the pivot ₹268.00 on volume +7804.9% vs normal; last close ₹240.33, -10.3% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-02-03 | Breakout on 2026-05-06 over the pivot ₹227.85 on volume +178.3% vs normal; last close ₹240.33, +5.5% from the pivot | no | clear uptrend, vs market, rounded, upper half |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
