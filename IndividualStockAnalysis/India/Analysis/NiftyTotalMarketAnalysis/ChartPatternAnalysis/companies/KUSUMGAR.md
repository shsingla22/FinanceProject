# KUSUMGAR — KUSUMGAR LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 51 sessions; pivot ₹608.00 is 12.3% above the last close ₹541.45.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/KUSUMGAR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 735). Its size segment is the Nifty Microcap 250. Over the last year: the stock -10.2%, Nifty 500 +4.2%, Nifty Microcap 250 -1.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹541.45 | ₹659.50 | ₹505.40 | 17.9% | ₹551.56 | — | 215,404 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹652.00 | 2026-09-23 | ₹652.00 |
| 1st bottom | 2026-10-30 | ₹526.00 |
| middle of the W | 2026-11-05 | ₹608.00 |
| 2nd bottom -3.9% | 2026-11-20 | ₹505.40 |
| Pivot | 2026-11-05 | ₹608.00 |
| Last close | 2026-12-07 | ₹541.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 49 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 49 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 6.3%; the stock's usual weekly range 10.6%); ranges 8.4%, 5.6%, 3.8%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.5% from the peak ₹652.00 (2026-09-23) to the low ₹505.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.5% against the Nifty 500's 6.6% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-23 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹505.40 (2026-11-20) is -3.9% against the first ₹526.00 (2026-10-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹608.00 (2026-11-05) is 6.7% below the peak ₹652.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹608.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-05 | Flat base forming for 22 sessions; pivot ₹608.00 is 12.3% above the last close ₹541.45 | no | prior uptrend, flat length, flat depth |
| Double bottom | 2026-08-10 | Breakout on 2026-09-23 over the pivot ₹622.70; last close ₹541.45, -13.0% from the pivot | no | vs market, base length |
| Flat base | 2026-07-16 | Breakout on 2026-08-06 over the pivot ₹648.00; last close ₹541.45, -16.4% from the pivot — since fallen below the base's last low | no | flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
