# BIRLACORPN — Birla Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 290 sessions; pivot ₹1,103.45 is 36.6% above the last close ₹807.85.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/BIRLACORPN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹807.85 | ₹1,134.00 | ₹756.05 | 28.8% | ₹811.23 | ₹888.90 | 59,641 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,346.10 | 2025-10-06 | ₹1,346.10 |
| 1st bottom | 2026-03-16 | ₹769.60 |
| middle of the W | 2026-05-11 | ₹1,103.45 |
| 2nd bottom +2.6% | 2026-09-16 | ₹789.90 |
| Pivot | 2026-05-11 | ₹1,103.45 |
| Last close | 2026-12-07 | ₹807.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.3% under the year's high ₹1,535.30 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.9% from ₹910.25 (2025-03-03) to ₹1,346.10 (2025-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 10.7%, 5.0%, 5.2%, 3.8%, 4.1%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-17) traded 47.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-20, 2026-03-27, 2026-05-15, 2026-07-17); 3 such down week(s) (2026-07-31, 2026-10-16, 2026-10-23) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 42.8% from the peak ₹1,346.10 (2025-10-06) to the low ₹769.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 42.8% against the Nifty 500's 11.2% over the same weeks: 3.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 14.0 months, 2025-10-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹789.90 (2026-09-16) is +2.6% against the first ₹769.60 (2026-03-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,103.45 (2026-05-11) is 18.0% below the peak ₹1,346.10 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,103.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-30 | Flat base forming for 46 sessions; pivot ₹857.80 is 6.2% above the last close ₹807.85 | no | clear uptrend, prior uptrend |
| Flat base | 2026-04-17 | Breakout on 2026-05-11 over the pivot ₹1,009.00 on volume +1072.9% vs normal; last close ₹807.85, -19.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
