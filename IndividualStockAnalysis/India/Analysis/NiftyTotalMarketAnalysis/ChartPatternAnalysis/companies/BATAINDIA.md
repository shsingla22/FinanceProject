# BATAINDIA — Bata India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 203 sessions; pivot ₹803.30 is 32.8% above the last close ₹605.00.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, middle.

![weekly chart with the general market](../charts/BATAINDIA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -37.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹605.00 | ₹1,004.05 | ₹593.40 | 39.7% | ₹626.05 | ₹664.74 | 178,337 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹958.55 | 2026-02-10 | ₹958.55 |
| 1st bottom | 2026-03-30 | ₹605.00 |
| middle of the W | 2026-06-18 | ₹803.30 |
| 2nd bottom -0.9% | 2026-10-13 | ₹599.60 |
| Pivot | 2026-06-18 | ₹803.30 |
| Last close | 2026-12-07 | ₹605.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.7% under the year's high ₹1,424.60 (2025-02-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.3% from ₹838.95 (2026-01-27) to ₹958.55 (2026-02-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.7%); ranges 6.4%, 3.0%, 4.1%, 3.3%, 6.0%, 1.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 37.4% from the peak ₹958.55 (2026-02-10) to the low ₹599.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 37.4% against the Nifty 500's 13.7% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-10 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹599.60 (2026-10-13) is -0.9% against the first ₹605.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹803.30 (2026-06-18) is 16.2% below the peak ₹958.55 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹803.30 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-14 | Right side of the W forming for 78 sessions; pivot ₹683.00 is 12.9% above the last close ₹605.00 | no | clear uptrend, prior uptrend |
| Double bottom | 2026-10-27 | Right side of the W forming for 29 sessions; pivot ₹639.90 is 5.8% above the last close ₹605.00 | no | clear uptrend, prior uptrend, depth, vs market, base length, upper half, above 10wk |
| Flat base | 2026-10-27 | Flat base forming for 29 sessions; pivot ₹683.00 is 12.9% above the last close ₹605.00 | no | clear uptrend, prior uptrend |
| Double bottom | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹708.80 on volume +8087.0% vs normal; last close ₹605.00, -14.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge |
| Flat base | 2026-04-22 | Breakout on 2026-06-18 over the pivot ₹779.00 on volume +8087.0% vs normal; last close ₹605.00, -22.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
