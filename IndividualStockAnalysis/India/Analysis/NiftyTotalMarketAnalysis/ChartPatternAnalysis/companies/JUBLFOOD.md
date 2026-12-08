# JUBLFOOD — Jubilant Foodworks Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 70 sessions; pivot ₹465.00 is 13.2% above the last close ₹410.80.** Does not qualify — fails clear uptrend, prior uptrend, vs market.

![weekly chart with the general market](../charts/JUBLFOOD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -32.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹410.80 | ₹610.50 | ₹397.30 | 32.7% | ₹422.73 | ₹443.01 | 1,859,767 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹527.85 | 2026-08-26 | ₹527.85 |
| 1st bottom | 2026-10-23 | ₹397.80 |
| middle of the W | 2026-11-08 | ₹465.00 |
| 2nd bottom -0.1% | 2026-12-07 | ₹397.30 |
| Pivot | 2026-11-08 | ₹465.00 |
| Last close | 2026-12-07 | ₹410.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹667.75 (2025-09-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.2% from ₹408.55 (2026-07-24) to ₹527.85 (2026-08-26) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 5.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 38.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.7% from the peak ₹527.85 (2026-08-26) to the low ₹397.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.7% against the Nifty 500's 9.0% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.4 months, 2026-08-26 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹397.30 (2026-12-07) is -0.1% against the first ₹397.80 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹465.00 (2026-11-08) is 11.9% below the peak ₹527.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹465.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-08 | Right side of the W forming for 20 sessions; pivot ₹437.90 is 6.6% above the last close ₹410.80 | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-11-08 | Flat base forming for 20 sessions; pivot ₹465.00 is 13.2% above the last close ₹410.80 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-08-05 | Second base forming for 85 sessions; pivot ₹527.85 is 28.5% above the last close ₹410.80 | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-02-11 | Breakout on 2026-08-14 over the pivot ₹498.75 on volume +308.3% vs normal; last close ₹410.80, -17.6% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-04-23 | Breakout on 2026-08-03 over the pivot ₹457.40 on volume +48.6% vs normal; last close ₹410.80, -10.2% from the pivot | no | clear uptrend, prior uptrend, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
