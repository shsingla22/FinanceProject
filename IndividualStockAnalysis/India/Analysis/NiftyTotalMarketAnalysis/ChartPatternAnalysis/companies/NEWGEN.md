# NEWGEN — Newgen Software Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 196 sessions; pivot ₹607.00 is 40.6% above the last close ₹431.85.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/NEWGEN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -50.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹431.85 | ₹918.00 | ₹401.05 | 53.0% | ₹440.26 | ₹481.35 | 846,876 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹637.50 | 2026-02-19 | ₹637.50 |
| 1st bottom | 2026-03-30 | ₹401.05 |
| middle of the W | 2026-07-13 | ₹607.00 |
| 2nd bottom +0.6% | 2026-11-19 | ₹403.50 |
| Pivot | 2026-07-13 | ₹607.00 |
| Last close | 2026-12-07 | ₹431.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 53.7% under the year's high ₹1,377.15 (2025-05-20) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 39.0% from ₹458.65 (2026-02-17) to ₹637.50 (2026-02-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 9.3%, 6.1%, 4.4%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 12.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-07-10, 2026-07-17); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 37.1% from the peak ₹637.50 (2026-02-19) to the low ₹401.05 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.1% against the Nifty 500's 12.6% over the same weeks: 2.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.6 months, 2026-02-19 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹403.50 (2026-11-19) is +0.6% against the first ₹401.05 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹607.00 (2026-07-13) is 4.8% below the peak ₹637.50 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹607.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-30 | Breakout on 2026-07-13 over the pivot ₹542.90 on volume +1033.0% vs normal; last close ₹431.85, -20.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Cup with handle | 2026-06-03 | Breakout on 2026-07-10 over the pivot ₹514.90 on volume +1187.7% vs normal; last close ₹431.85, -16.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-06-03 | Breakout on 2026-07-10 over the pivot ₹514.90 on volume +1187.7% vs normal; last close ₹431.85, -16.1% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
