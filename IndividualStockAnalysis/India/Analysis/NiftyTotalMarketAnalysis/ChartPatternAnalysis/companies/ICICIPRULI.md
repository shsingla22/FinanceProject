# ICICIPRULI — ICICI Prudential Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 100 sessions; pivot ₹501.45 is 6.2% above the last close ₹472.00.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/ICICIPRULI.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -24.1%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹472.00 | ₹706.80 | ₹401.65 | 33.2% | ₹450.59 | ₹479.39 | 1,811,622 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹531.95 | 2026-07-15 | ₹531.95 |
| 1st bottom | 2026-09-10 | ₹455.30 |
| middle of the W | 2026-09-18 | ₹501.45 |
| 2nd bottom -3.0% | 2026-10-01 | ₹441.80 |
| Pivot | 2026-09-18 | ₹501.45 |
| Last close | 2026-12-07 | ₹472.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.7% under the year's high ₹706.80 (2026-01-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.8% from ₹459.50 (2026-06-11) to ₹531.95 (2026-07-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 8.3%, 9.5%, 5.8%, 6.3%, 6.3%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 57.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-16) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.9% from the peak ₹531.95 (2026-07-15) to the low ₹441.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.9% against the Nifty 500's 8.2% over the same weeks: 2.1x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹441.80 (2026-10-01) is -3.0% against the first ₹455.30 (2026-09-10) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹501.45 (2026-09-18) is 5.7% below the peak ₹531.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹501.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-02-04 | Breakout on 2026-02-25 over the pivot ₹667.80 on volume -53.2% vs normal; last close ₹472.00, -29.3% from the pivot — since fallen below the base's last low | no | prior uptrend, flat length, breakout volume |
| Base on top of base | 2025-12-10 | Breakout on 2025-12-31 over the pivot ₹658.00 on volume +25.1% vs normal; last close ₹472.00, -28.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Cup with handle | 2025-08-18 | Breakout on 2025-12-10 over the pivot ₹635.30 on volume +46.3% vs normal; last close ₹472.00, -25.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk |
| Double bottom | 2025-07-15 | Breakout on 2025-12-10 over the pivot ₹635.30 on volume +46.3% vs normal; last close ₹472.00, -25.7% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk |
| Base on top of base | 2025-11-12 | Breakout on 2025-12-10 over the pivot ₹635.30 on volume +46.3% vs normal; last close ₹472.00, -25.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
