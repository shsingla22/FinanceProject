# MVELECTRO — MV ELECTROSYSTEMS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 36 sessions; pivot ₹858.85 is 14.8% above the last close ₹747.85.** Does not qualify — fails vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/MVELECTRO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,144). It ranks 1,144 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +19.8%, Nifty 500 +2.1%, Nifty Microcap 250 -3.5%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹747.85 | ₹1,015.00 | ₹516.55 | 26.3% | ₹792.76 | — | 2,086,185 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,015.00 | 2026-10-15 | ₹1,015.00 |
| 1st bottom | 2026-11-02 | ₹700.90 |
| middle of the W | 2026-11-17 | ₹858.85 |
| 2nd bottom +1.8% | 2026-12-07 | ₹713.55 |
| Pivot | 2026-11-17 | ₹858.85 |
| Last close | 2026-12-07 | ₹747.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 48 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 48 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 9.1%; the stock's usual weekly range 15.1%); ranges 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 34.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.9% from the peak ₹1,015.00 (2026-10-15) to the low ₹700.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.9% against the Nifty 500's 3.8% over the same weeks: 8.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.7 months, 2026-10-15 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹713.55 (2026-12-07) is +1.8% against the first ₹700.90 (2026-11-02) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹858.85 (2026-11-17) is 15.4% below the peak ₹1,015.00 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹858.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-09 | Breakout on 2026-10-14 over the pivot ₹970.00; last close ₹747.85, -22.9% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
