# BHARTIHEXA — Bharti Hexacom Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹1,725.40 is 11.6% above the last close ₹1,545.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/BHARTIHEXA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -11.6%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,545.80 | ₹1,850.50 | ₹1,359.20 | 16.5% | ₹1,604.64 | ₹1,554.52 | 235,319 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,759.00 | 2026-11-03 | ₹1,759.00 |
| 1st bottom | 2026-11-12 | ₹1,579.80 |
| middle of the W | 2026-11-16 | ₹1,725.40 |
| 2nd bottom -5.3% | 2026-12-04 | ₹1,495.60 |
| Pivot | 2026-11-16 | ₹1,725.40 |
| Last close | 2026-12-07 | ₹1,545.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.1% under the year's high ₹1,955.60 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.4% from ₹1,359.20 (2026-10-06) to ₹1,759.00 (2026-11-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 6.2%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 10.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.0% from the peak ₹1,759.00 (2026-11-03) to the low ₹1,495.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.0% against the Nifty 500's 1.4% over the same weeks: 10.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-03 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,495.60 (2026-12-04) is -5.3% against the first ₹1,579.80 (2026-11-12) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,725.40 (2026-11-16) is 1.9% below the peak ₹1,759.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,725.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹1,759.00 is 13.8% above the last close ₹1,545.80 | no | clear uptrend, prior uptrend, flat length, sideways |
| Base on top of base | 2026-10-15 | Breakout on 2026-11-03 over the pivot ₹1,702.00 on volume +146.1% vs normal; last close ₹1,545.80, -9.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-07-30 | Breakout on 2026-10-14 over the pivot ₹1,567.40 on volume -19.2% vs normal; last close ₹1,545.80, -1.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk, handle drop, breakout volume |
| Base on top of base | 2026-05-19 | Breakout on 2026-07-15 over the pivot ₹1,629.00 on volume +1.5% vs normal; last close ₹1,545.80, -5.1% from the pivot | no | clear uptrend, market new lows, breakout volume |
| Ascending base | 2026-03-19 | Breakout on 2026-07-15 over the pivot ₹1,623.00 on volume +1.5% vs normal; last close ₹1,545.80, -4.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |
| Double bottom | 2026-02-09 | Breakout on 2026-05-18 over the pivot ₹1,585.90 on volume +57.3% vs normal; last close ₹1,545.80, -2.5% from the pivot | no | clear uptrend, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
