# SRF — SRF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 234 sessions; pivot ₹2,970.00 is 13.2% above the last close ₹2,622.60.** Does not qualify — fails base length, second bottom.

![weekly chart with the general market](../charts/SRF.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.3%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,622.60 | ₹3,143.00 | ₹2,178.30 | 16.6% | ₹2,488.19 | ₹2,593.64 | 308,459 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,143.00 | 2025-12-26 | ₹3,143.00 |
| 1st bottom | 2026-04-06 | ₹2,355.00 |
| middle of the W | 2026-07-21 | ₹2,970.00 |
| 2nd bottom +2.7% | 2026-09-29 | ₹2,417.90 |
| Pivot | 2026-07-21 | ₹2,970.00 |
| Last close | 2026-12-07 | ₹2,622.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 5.5% under the year's high ₹3,325.00 (2025-07-10); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 43.1% from ₹2,196.85 (2024-12-30) to ₹3,143.00 (2025-12-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.1%); ranges 6.9%, 4.3%, 4.3%, 3.2%, 3.7%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 52.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-05-08); 2 such down week(s) (2026-07-24, 2026-10-23) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.1% from the peak ₹3,143.00 (2025-12-26) to the low ₹2,355.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.1% against the Nifty 500's 14.8% over the same weeks: 1.7x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.4 months, 2025-12-26 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹2,417.90 (2026-09-29) is +2.7% against the first ₹2,355.00 (2026-04-06) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹2,970.00 (2026-07-21) is 5.5% below the peak ₹3,143.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹2,970.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-02-03 | Breakout on 2026-07-16 over the pivot ₹2,859.50 on volume +162.4% vs normal; last close ₹2,622.60, -8.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, shakeout, upper half, above 10wk |
| Flat base | 2026-05-11 | Breakout on 2026-07-16 over the pivot ₹2,859.50 on volume +162.4% vs normal; last close ₹2,622.60, -8.3% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
