# SANDUMA — Sandur Manganese & Iron Ores Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 89 sessions; pivot ₹187.61 is 17.0% above the last close ₹160.39.** Does not qualify — fails clear uptrend, vs market, second bottom.

![weekly chart with the general market](../charts/SANDUMA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -24.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹160.39 | ₹273.00 | ₹153.30 | 41.2% | ₹168.47 | ₹191.82 | 893,244 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹218.25 | 2026-07-30 | ₹218.25 |
| 1st bottom | 2026-10-23 | ₹153.30 |
| middle of the W | 2026-11-12 | ₹187.61 |
| 2nd bottom +2.7% | 2026-11-30 | ₹157.42 |
| Pivot | 2026-11-12 | ₹187.61 |
| Last close | 2026-12-07 | ₹160.39 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 20.1% under the year's high ₹273.00 (2026-01-05) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 54.4% from ₹141.37 (2025-08-28) to ₹218.25 (2026-07-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 2 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 5.3%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 63.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 29.8% from the peak ₹218.25 (2026-07-30) to the low ₹153.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 29.8% against the Nifty 500's 10.0% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.3 months, 2026-07-30 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹157.42 (2026-11-30) is +2.7% against the first ₹153.30 (2026-10-23) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹187.61 (2026-11-12) is 14.0% below the peak ₹218.25 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹187.61 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹187.61 is 17.0% above the last close ₹160.39 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |
| Double bottom | 2025-10-15 | Breakout on 2025-12-24 over the pivot ₹227.80 on volume +658.3% vs normal; last close ₹160.39, -29.6% from the pivot | no | vs market, base length |
| Flat base | 2025-10-15 | Breakout on 2025-12-24 over the pivot ₹237.88 on volume +658.3% vs normal; last close ₹160.39, -32.6% from the pivot — since fallen below the base's last low | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
