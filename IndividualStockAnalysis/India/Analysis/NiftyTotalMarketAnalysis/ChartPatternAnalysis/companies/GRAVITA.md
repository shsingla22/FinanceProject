# GRAVITA — Gravita India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 233 sessions; pivot ₹1,870.00 is 29.0% above the last close ₹1,449.20.** Does not qualify — fails clear uptrend, base length, second bottom.

![weekly chart with the general market](../charts/GRAVITA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -19.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,449.20 | ₹1,913.60 | ₹1,266.90 | 24.3% | ₹1,456.30 | ₹1,608.04 | 207,323 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,913.60 | 2025-12-29 | ₹1,913.60 |
| 1st bottom | 2026-04-02 | ₹1,266.90 |
| middle of the W | 2026-07-13 | ₹1,870.00 |
| 2nd bottom +2.6% | 2026-10-26 | ₹1,300.00 |
| Pivot | 2026-07-13 | ₹1,870.00 |
| Last close | 2026-12-07 | ₹1,449.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.3% under the year's high ₹2,369.95 (2024-12-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.7% from ₹1,379.65 (2025-04-07) to ₹1,913.60 (2025-12-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 11.9%, 4.2%, 4.7%, 4.2%, 4.7%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 99.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-05-08, 2026-07-10, 2026-10-09); 2 such down week(s) (2026-04-02, 2026-07-31) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 33.8% from the peak ₹1,913.60 (2025-12-29) to the low ₹1,266.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 33.8% against the Nifty 500's 14.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.3 months, 2025-12-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,300.00 (2026-10-26) is +2.6% against the first ₹1,266.90 (2026-04-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,870.00 (2026-07-13) is 2.3% below the peak ₹1,913.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,870.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-12 | Flat base forming for 39 sessions; pivot ₹1,555.70 is 7.3% above the last close ₹1,449.20 | no | clear uptrend, prior uptrend, flat depth |
| Flat base | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹1,853.00 on volume +124.6% vs normal; last close ₹1,449.20, -21.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-07-07 over the pivot ₹1,784.60 on volume +21.3% vs normal; last close ₹1,449.20, -18.8% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, breakout volume |
| Cup with handle | 2025-12-29 | Breakout on 2026-02-10 over the pivot ₹1,689.20 on volume +117.7% vs normal; last close ₹1,449.20, -14.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
