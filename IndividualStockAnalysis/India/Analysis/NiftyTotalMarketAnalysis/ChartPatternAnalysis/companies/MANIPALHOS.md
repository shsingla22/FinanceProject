# MANIPALHOS — MANIPAL HEALTH ENTERPRI L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-04 over the pivot ₹769.75 on volume +19.6% vs normal; last close ₹780.20, +1.4% from the pivot.** Does not qualify — fails vs market, second bottom, breakout volume.

![weekly chart with the general market](../charts/MANIPALHOS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 122). Its size segment is the Nifty Midcap 150. Over the last year: the stock +17.0%, Nifty 500 +2.1%, Nifty Midcap 150 -2.5%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹780.20 | ₹815.00 | ₹597.00 | 4.3% | ₹691.62 | — | 1,132,604 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹815.00 | 2026-08-28 | ₹815.00 |
| 1st bottom | 2026-09-16 | ₹690.40 |
| middle of the W | 2026-09-22 | ₹769.75 |
| 2nd bottom -4.1% | 2026-10-05 | ₹662.35 |
| Pivot | 2026-09-22 | ₹769.75 |
| Breakout | 2026-12-04 | ₹770.10 |
| Last close | 2026-12-07 | ₹780.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 17 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 17 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 31.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.7% from the peak ₹815.00 (2026-08-28) to the low ₹662.35 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.7% against the Nifty 500's 7.1% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-08-28 to 2026-12-04 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹662.35 (2026-10-05) is -4.1% against the first ₹690.40 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹769.75 (2026-09-22) is 5.6% below the peak ₹815.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹769.75 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +19.6% against the 50-day average on 2026-12-04 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹770.10, +0.0% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
