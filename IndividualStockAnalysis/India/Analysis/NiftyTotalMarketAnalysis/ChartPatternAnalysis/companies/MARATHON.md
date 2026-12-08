# MARATHON — MARATHON NXTGEN REALT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 279 sessions; pivot ₹528.00 is 24.6% above the last close ₹423.90.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/MARATHON.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,051). It ranks 1,051 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -23.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹423.90 | ₹580.00 | ₹344.05 | 26.9% | ₹405.75 | ₹407.45 | 115,108 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹678.05 | 2025-10-21 | ₹678.05 |
| 1st bottom | 2026-03-30 | ₹368.30 |
| middle of the W | 2026-05-07 | ₹528.00 |
| 2nd bottom +2.1% | 2026-07-24 | ₹376.20 |
| Pivot | 2026-05-07 | ₹528.00 |
| Last close | 2026-12-07 | ₹423.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.9% under the year's high ₹769.45 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 92.6% from ₹352.05 (2025-03-11) to ₹678.05 (2025-10-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 6.5%; the stock's usual weekly range 10.8%); ranges 10.9%, 11.4%, 5.6%, 6.6%, 6.3%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-20) traded 44.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-09-04); 1 such down week(s) (2026-08-21) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 45.7% from the peak ₹678.05 (2025-10-21) to the low ₹368.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 45.7% against the Nifty 500's 14.8% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.5 months, 2025-10-21 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹376.20 (2026-07-24) is +2.1% against the first ₹368.30 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹528.00 (2026-05-07) is 22.1% below the peak ₹678.05 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹528.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-07 | Right side of the W forming for 147 sessions; pivot ₹454.30 is 7.2% above the last close ₹423.90 | no | clear uptrend, vs market, base length, second bottom, upper half |
| Base on top of base | 2026-11-20 | Second base forming for 11 sessions; pivot ₹454.30 is 7.2% above the last close ₹423.90 | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-09-08 | Breakout on 2026-11-20 over the pivot ₹443.00 on volume +220.5% vs normal; last close ₹423.90, -4.3% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, no wedge |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-07 over the pivot ₹509.95 on volume +26.7% vs normal; last close ₹423.90, -16.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-03-11 | Breakout on 2026-04-08 over the pivot ₹446.00 on volume -33.6% vs normal; last close ₹423.90, -5.0% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
