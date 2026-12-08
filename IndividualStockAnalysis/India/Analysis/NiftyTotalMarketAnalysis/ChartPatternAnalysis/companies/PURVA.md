# PURVA — Puravankara Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 24 sessions; pivot ₹208.00 is 4.5% above the last close ₹199.03.** Does not qualify — fails clear uptrend, depth, vs market, base length.

![weekly chart with the general market](../charts/PURVA.png)

**The market around it.** It ranks 827 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹199.03 | ₹287.30 | ₹160.69 | 30.7% | ₹198.86 | ₹210.62 | 147,050 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹215.92 | 2026-11-03 | ₹215.92 |
| 1st bottom | 2026-11-06 | ₹198.00 |
| middle of the W | 2026-11-11 | ₹208.00 |
| 2nd bottom -2.1% | 2026-11-25 | ₹193.82 |
| Pivot | 2026-11-11 | ₹208.00 |
| Last close | 2026-12-07 | ₹199.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹287.30 (2025-12-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.4% from ₹160.69 (2026-03-30) to ₹215.92 (2026-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 5.6%, 6.9%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.2% from the peak ₹215.92 (2026-11-03) to the low ₹193.82 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.2% against the Nifty 500's 1.4% over the same weeks: 7.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-03 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹193.82 (2026-11-25) is -2.1% against the first ₹198.00 (2026-11-06) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹208.00 (2026-11-11) is 3.7% below the peak ₹215.92 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹208.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹215.92 is 8.5% above the last close ₹199.03 | no | clear uptrend, flat length |
| Double bottom | 2026-08-17 | Breakout on 2026-09-04 over the pivot ₹227.34 on volume +1659.6% vs normal; last close ₹199.03, -12.5% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-04-15 | Breakout on 2026-05-19 over the pivot ₹226.70 on volume +1094.4% vs normal; last close ₹199.03, -12.2% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2025-10-23 | Breakout on 2025-12-23 over the pivot ₹255.85 on volume +14408.3% vs normal; last close ₹199.03, -22.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
