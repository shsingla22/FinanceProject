# GILLETTE — Gillette India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 208 sessions; pivot ₹8,433.50 is 10.2% above the last close ₹7,651.00.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart with the general market](../charts/GILLETTE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -10.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,651.00 | ₹8,925.00 | ₹6,860.00 | 14.3% | ₹7,284.50 | ₹7,472.03 | 21,950 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹8,925.00 | 2026-02-03 | ₹8,925.00 |
| 1st bottom | 2026-03-30 | ₹7,206.00 |
| middle of the W | 2026-05-27 | ₹8,433.50 |
| 2nd bottom +0.6% | 2026-08-31 | ₹7,248.00 |
| Pivot | 2026-05-27 | ₹8,433.50 |
| Last close | 2026-12-07 | ₹7,651.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.4% under the year's high ₹11,500.00 (2025-07-15) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.4% from ₹7,411.65 (2025-02-17) to ₹8,925.00 (2026-02-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 7.8%, 4.5%, 3.7%, 3.3%, 5.3%, 2.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 92.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-29); 2 such down week(s) (2026-07-31, 2026-09-25) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.3% from the peak ₹8,925.00 (2026-02-03) to the low ₹7,206.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.3% against the Nifty 500's 13.7% over the same weeks: 1.4x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 10.1 months, 2026-02-03 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹7,248.00 (2026-08-31) is +0.6% against the first ₹7,206.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹8,433.50 (2026-05-27) is 5.5% below the peak ₹8,925.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹8,433.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-27 | Breakout on 2026-12-07 over the pivot ₹7,600.00 on volume +29.4% vs normal; last close ₹7,651.00, +0.7% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk, breakout volume |
| Double bottom | 2026-07-27 | Breakout on 2026-12-07 over the pivot ₹7,600.00 on volume +29.4% vs normal; last close ₹7,651.00, +0.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, breakout volume |
| Flat base | 2026-11-05 | Breakout on 2026-12-07 over the pivot ₹7,600.00 on volume +29.4% vs normal; last close ₹7,651.00, +0.7% from the pivot | no | clear uptrend, prior uptrend, flat length, breakout volume |
| Double bottom | 2025-11-27 | Breakout on 2026-01-30 over the pivot ₹8,529.50 on volume +493.4% vs normal; last close ₹7,651.00, -10.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
