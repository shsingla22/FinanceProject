# VGUARD — V-Guard Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-17 over the pivot ₹341.95 on volume +74.6% vs normal; last close ₹300.70, -12.1% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/VGUARD.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹300.70 | ₹356.45 | ₹252.45 | 15.6% | ₹292.61 | ₹305.80 | 1,278,229 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹356.45 | 2026-02-02 | ₹356.45 |
| 1st bottom | 2026-03-02 | ₹290.00 |
| middle of the W | 2026-05-06 | ₹341.95 |
| 2nd bottom +2.1% | 2026-06-02 | ₹296.20 |
| Pivot | 2026-05-06 | ₹341.95 |
| Breakout | 2026-08-17 | ₹343.95 |
| Last close | 2026-12-07 | ₹300.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.0% under the year's high ₹409.75 (2025-07-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 19.6% from ₹298.00 (2026-01-16) to ₹356.45 (2026-02-02) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 3.7%, 2.7%, 4.9%, 15.3%, 6.7%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-06) traded 60.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-14); 3 such down week(s) (2026-03-27, 2026-05-15, 2026-05-22) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.6% from the peak ₹356.45 (2026-02-02) to the low ₹290.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.6% against the Nifty 500's 4.0% over the same weeks: 4.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.4 months, 2026-02-02 to 2026-08-17 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹296.20 (2026-06-02) is +2.1% against the first ₹290.00 (2026-03-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹341.95 (2026-05-06) is 4.1% below the peak ₹356.45 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹341.95 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +74.6% against the 50-day average on 2026-08-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹343.95, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-06 | Breakout on 2026-08-06 over the pivot ₹317.65 on volume +201.2% vs normal; last close ₹300.70, -5.3% from the pivot | no | clear uptrend, prior uptrend, vs market |
| Flat base | 2026-01-01 | Breakout on 2026-01-30 over the pivot ₹351.20 on volume +74.8% vs normal; last close ₹300.70, -14.4% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
