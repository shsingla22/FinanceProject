# NSLNISP — NMDC Steel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 130 sessions; pivot ₹49.40 is 32.5% above the last close ₹37.29.** Does not qualify — fails clear uptrend, vs market, second bottom.

![weekly chart with the general market](../charts/NSLNISP.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹37.29 | ₹53.75 | ₹33.01 | 30.6% | ₹38.76 | ₹42.40 | 4,188,215 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹53.75 | 2026-06-02 | ₹53.75 |
| 1st bottom | 2026-08-20 | ₹39.30 |
| middle of the W | 2026-08-28 | ₹49.40 |
| 2nd bottom +2.4% | 2026-09-16 | ₹40.23 |
| Pivot | 2026-08-28 | ₹49.40 |
| Last close | 2026-12-07 | ₹37.29 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 62.8% from ₹33.01 (2026-03-30) to ₹53.75 (2026-06-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.1%, 6.1%, 6.7%, 2.5%, 4.5%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 26.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-11-13); 1 such down week(s) (2026-08-21) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.9% from the peak ₹53.75 (2026-06-02) to the low ₹39.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.9% against the Nifty 500's 2.2% over the same weeks: 12.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.2 months, 2026-06-02 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹40.23 (2026-09-16) is +2.4% against the first ₹39.30 (2026-08-20) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹49.40 (2026-08-28) is 8.1% below the peak ₹53.75 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹49.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-28 | Right side of the W forming for 68 sessions; pivot ₹42.48 is 13.9% above the last close ₹37.29 | no | vs market, upper half, above 10wk, handle drop |
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹42.48 is 13.9% above the last close ₹37.29 | no | clear uptrend, prior uptrend, flat length |
| Base on top of base | 2026-04-10 | Breakout on 2026-05-07 over the pivot ₹43.54 on volume +102.5% vs normal; last close ₹37.29, -14.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Flat base | 2026-03-02 | Breakout on 2026-04-10 over the pivot ₹41.74 on volume +95.3% vs normal; last close ₹37.29, -10.7% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2025-10-29 | Breakout on 2025-12-31 over the pivot ₹44.16 on volume +581.1% vs normal; last close ₹37.29, -15.6% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
