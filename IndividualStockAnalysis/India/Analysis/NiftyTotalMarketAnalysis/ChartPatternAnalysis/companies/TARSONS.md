# TARSONS — TARSONS PRODUCTS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 78 sessions; pivot ₹356.85 is 27.3% above the last close ₹280.30.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/TARSONS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,228). It ranks 1,228 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +21.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹280.30 | ₹375.00 | ₹164.45 | 25.2% | ₹303.59 | ₹295.04 | 91,345 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹375.00 | 2026-08-14 | ₹375.00 |
| 1st bottom | 2026-09-16 | ₹287.10 |
| middle of the W | 2026-09-21 | ₹356.85 |
| 2nd bottom -0.7% | 2026-11-02 | ₹285.10 |
| Pivot | 2026-09-21 | ₹356.85 |
| Last close | 2026-12-07 | ₹280.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.3% under the year's high ₹379.95 (2025-08-12); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 128.0% from ₹164.45 (2026-03-30) to ₹375.00 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.5%); ranges 14.0%, 8.6%, 7.7%, 5.1%, 8.0%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 1.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.0% from the peak ₹375.00 (2026-08-14) to the low ₹285.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.0% against the Nifty 500's 9.2% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-14 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹285.10 (2026-11-02) is -0.7% against the first ₹287.10 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹356.85 (2026-09-21) is 4.8% below the peak ₹375.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹356.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-21 | Right side of the W forming for 53 sessions; pivot ₹332.00 is 18.4% above the last close ₹280.30 | no | vs market, base length |
| Flat base | 2026-11-11 | Flat base forming for 18 sessions; pivot ₹332.00 is 18.4% above the last close ₹280.30 | no | clear uptrend, flat length, flat depth, sideways |
| Base on top of base | 2026-06-17 | Breakout on 2026-07-06 over the pivot ₹284.40 on volume +1052.1% vs normal; last close ₹280.30, -1.4% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-05-07 | Breakout on 2026-06-17 over the pivot ₹257.50 on volume +10455.8% vs normal; last close ₹280.30, +8.9% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
