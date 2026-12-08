# PRICOLLTD — Pricol Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 74 sessions; pivot ₹758.00 is 21.3% above the last close ₹625.00.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/PRICOLLTD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +0.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹625.00 | ₹823.00 | ₹508.95 | 24.1% | ₹656.96 | ₹667.37 | 757,221 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹823.00 | 2026-08-20 | ₹823.00 |
| 1st bottom | 2026-10-23 | ₹611.90 |
| middle of the W | 2026-11-13 | ₹758.00 |
| 2nd bottom -2.2% | 2026-11-16 | ₹598.30 |
| Pivot | 2026-11-13 | ₹758.00 |
| Last close | 2026-12-07 | ₹625.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 96.4% from ₹418.95 (2025-08-12) to ₹823.00 (2026-08-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 17.4%, 7.4%, 4.0%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-20) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.3% from the peak ₹823.00 (2026-08-20) to the low ₹598.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.3% against the Nifty 500's 9.2% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-20 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹598.30 (2026-11-16) is -2.2% against the first ₹611.90 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹758.00 (2026-11-13) is 7.9% below the peak ₹823.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹758.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Second base forming for 77 sessions; pivot ₹823.00 is 31.7% above the last close ₹625.00 | no | short advance |
| Cup with handle | 2026-02-16 | Breakout on 2026-07-27 over the pivot ₹644.30 on volume +53.1% vs normal; last close ₹625.00, -3.0% from the pivot | no | handle length, upper half, above 10wk, no wedge, handle drop |
| Flat base | 2026-05-15 | Breakout on 2026-07-27 over the pivot ₹644.30 on volume +53.1% vs normal; last close ₹625.00, -3.0% from the pivot | no | flat depth, sideways |
| Base on top of base | 2026-07-02 | Breakout on 2026-07-27 over the pivot ₹639.00 on volume +53.1% vs normal; last close ₹625.00, -2.2% from the pivot | no | second length, market new lows |
| Cup with handle | 2026-05-15 | Breakout on 2026-06-24 over the pivot ₹588.10 on volume +55.2% vs normal; last close ₹625.00, +6.3% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Ascending base | 2025-07-09 | Breakout on 2026-02-11 over the pivot ₹593.85 on volume +202.6% vs normal; last close ₹625.00, +5.2% from the pivot | no | clear uptrend, prior uptrend, market pullbacks |
| Cup with handle | 2025-11-20 | Breakout on 2026-01-02 over the pivot ₹677.90 on volume -24.3% vs normal; last close ₹625.00, -7.8% from the pivot | no | vs market, base length, upper half, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
