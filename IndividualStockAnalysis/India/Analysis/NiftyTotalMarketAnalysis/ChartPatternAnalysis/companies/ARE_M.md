# ARE&M — Amara Raja Energy & Mobility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 272 sessions; pivot ₹1,017.30 is 42.3% above the last close ₹715.00.** Does not qualify — fails clear uptrend, prior uptrend, base length, second bottom.

![weekly chart with the general market](../charts/ARE_M.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -24.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹715.00 | ₹1,017.30 | ₹670.00 | 29.7% | ₹723.68 | ₹815.50 | 463,284 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,023.00 | 2025-10-31 | ₹1,023.00 |
| 1st bottom | 2026-03-30 | ₹670.00 |
| middle of the W | 2026-08-12 | ₹1,017.30 |
| 2nd bottom +1.2% | 2026-10-26 | ₹678.00 |
| Pivot | 2026-08-12 | ₹1,017.30 |
| Last close | 2026-12-07 | ₹715.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.1% under the year's high ₹1,422.00 (2024-11-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 22.9% from ₹832.30 (2025-04-07) to ₹1,023.00 (2025-10-31) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 9.0%, 5.0%, 3.6%, 3.4%, 3.7%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-20) traded 41.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-29, 2026-08-14, 2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 34.5% from the peak ₹1,023.00 (2025-10-31) to the low ₹670.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 34.5% against the Nifty 500's 14.8% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.2 months, 2025-10-31 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹678.00 (2026-10-26) is +1.2% against the first ₹670.00 (2026-03-30) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,017.30 (2026-08-12) is 0.6% below the peak ₹1,023.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,017.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹773.95 is 8.2% above the last close ₹715.00 | no | clear uptrend, prior uptrend, flat length |
| Flat base | 2026-04-23 | Breakout on 2026-08-11 over the pivot ₹957.00 on volume +1027.8% vs normal; last close ₹715.00, -25.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Cup with handle | 2026-04-23 | Breakout on 2026-08-03 over the pivot ₹929.80 on volume +66.4% vs normal; last close ₹715.00, -23.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, upper half, above 10wk |
| Cup with handle | 2026-05-29 | Breakout on 2026-08-03 over the pivot ₹929.80 on volume +66.4% vs normal; last close ₹715.00, -23.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-04-23 | Breakout on 2026-08-03 over the pivot ₹929.80 on volume +66.4% vs normal; last close ₹715.00, -23.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
