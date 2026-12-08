# KARAMTARA — KARAMTARA ENGINEERING L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-03 over the pivot ₹395.80 on volume +7.0% vs normal; last close ₹389.15, -1.7% from the pivot.** Does not qualify — fails vs market, base length, breakout volume.

![weekly chart with the general market](../charts/KARAMTARA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 552). Its size segment is the Nifty Microcap 250. Over the last year: the stock +10.6%, Nifty 500 +7.0%, Nifty Microcap 250 -3.2%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹389.15 | ₹444.00 | ₹320.00 | 12.3% | ₹379.07 | — | 1,620,681 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹444.00 | 2026-10-06 | ₹444.00 |
| 1st bottom | 2026-10-28 | ₹338.60 |
| middle of the W | 2026-11-02 | ₹395.80 |
| 2nd bottom +0.1% | 2026-11-26 | ₹339.10 |
| Pivot | 2026-11-02 | ₹395.80 |
| Breakout | 2026-12-03 | ₹416.05 |
| Last close | 2026-12-07 | ₹389.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 12 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 12 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 48.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.7% from the peak ₹444.00 (2026-10-06) to the low ₹338.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.7% against the Nifty 500's 3.8% over the same weeks: 6.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.9 months, 2026-10-06 to 2026-12-03 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹339.10 (2026-11-26) is +0.1% against the first ₹338.60 (2026-10-28) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹395.80 (2026-11-02) is 10.9% below the peak ₹444.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹395.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +7.0% against the 50-day average on 2026-12-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹416.05, +5.1% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
