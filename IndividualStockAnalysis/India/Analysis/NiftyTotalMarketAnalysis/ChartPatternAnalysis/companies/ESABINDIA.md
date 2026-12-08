# ESABINDIA — ESAB INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 147 sessions; pivot ₹6,471.00 is 22.3% above the last close ₹5,290.50.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/ESABINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 634). Its size segment is the Nifty Microcap 250. Over the last year: the stock -6.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,290.50 | ₹7,319.50 | ₹4,901.50 | 27.7% | ₹5,254.25 | ₹5,689.98 | 3,591 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹7,319.50 | 2026-05-07 | ₹7,319.50 |
| 1st bottom | 2026-07-31 | ₹5,521.00 |
| middle of the W | 2026-08-14 | ₹6,471.00 |
| 2nd bottom -1.3% | 2026-09-29 | ₹5,447.00 |
| Pivot | 2026-08-14 | ₹6,471.00 |
| Last close | 2026-12-07 | ₹5,290.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 63.7% from ₹4,470.00 (2025-05-09) to ₹7,319.50 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 13.6%, 5.2%, 1.4%, 4.8%, 3.5%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 1 such down week(s) (2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.6% from the peak ₹7,319.50 (2026-05-07) to the low ₹5,447.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 7.1% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 7.0 months, 2026-05-07 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹5,447.00 (2026-09-29) is -1.3% against the first ₹5,521.00 (2026-07-31) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹6,471.00 (2026-08-14) is 11.6% below the peak ₹7,319.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹6,471.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-04 | Flat base forming for 23 sessions; pivot ₹5,625.00 is 6.3% above the last close ₹5,290.50 | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-07-20 | Breakout on 2026-08-12 over the pivot ₹5,983.00 on volume +1909.0% vs normal; last close ₹5,290.50, -11.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-02-11 | Breakout on 2026-04-17 over the pivot ₹5,654.50 on volume -31.7% vs normal; last close ₹5,290.50, -6.4% from the pivot (another base of the same kind, from 2025-12-11, broke out the same day) | no | base length, second bottom, breakout volume |
| Base on top of base | 2025-11-20 | Breakout on 2025-12-10 over the pivot ₹5,909.20 on volume +307.9% vs normal; last close ₹5,290.50, -10.5% from the pivot — since fallen below the base's last low (another base of the same kind, from 2025-07-21, broke out the same day) | no | clear uptrend, second length, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
