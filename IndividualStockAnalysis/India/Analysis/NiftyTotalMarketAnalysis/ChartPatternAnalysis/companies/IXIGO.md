# IXIGO — Le Travenues Technology Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 235 sessions; pivot ₹223.70 is 40.7% above the last close ₹158.96.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/IXIGO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -39.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹158.96 | ₹274.10 | ₹136.35 | 42.0% | ₹156.90 | ₹170.91 | 3,604,731 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹274.10 | 2025-12-24 | ₹274.10 |
| 1st bottom | 2026-06-08 | ₹151.27 |
| middle of the W | 2026-07-06 | ₹223.70 |
| 2nd bottom +3.0% | 2026-09-02 | ₹155.76 |
| Pivot | 2026-07-06 | ₹223.70 |
| Last close | 2026-12-07 | ₹158.96 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 19.2% under the year's high ₹339.15 (2025-10-16) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 134.3% from ₹117.00 (2025-03-04) to ₹274.10 (2025-12-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 18.3%, 4.7%, 9.8%, 8.9%, 9.1%, 4.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 44.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-09-04, 2026-10-23); 1 such down week(s) (2026-10-16) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 44.8% from the peak ₹274.10 (2025-12-24) to the low ₹151.27 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 44.8% against the Nifty 500's 14.8% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.4 months, 2025-12-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹155.76 (2026-09-02) is +3.0% against the first ₹151.27 (2026-06-08) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹223.70 (2026-07-06) is 18.4% below the peak ₹274.10 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹223.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-17 | Second base forming for 14 sessions; pivot ₹179.57 is 13.0% above the last close ₹158.96 | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-10-19 | Breakout on 2026-11-17 over the pivot ₹170.17 on volume +109.0% vs normal; last close ₹158.96, -6.6% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |
| Flat base | 2026-04-21 | Breakout on 2026-06-17 over the pivot ₹189.40 on volume +104.7% vs normal; last close ₹158.96, -16.1% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-05-25 | Breakout on 2026-06-12 over the pivot ₹177.84 on volume +516.3% vs normal; last close ₹158.96, -10.6% from the pivot | no | clear uptrend, on top, second length, market new lows |
| Double bottom | 2026-04-21 | Breakout on 2026-05-22 over the pivot ₹168.32 on volume +697.5% vs normal; last close ₹158.96, -5.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
