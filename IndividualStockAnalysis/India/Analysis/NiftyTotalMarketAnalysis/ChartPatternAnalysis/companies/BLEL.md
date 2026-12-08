# BLEL — BEHARI LAL ENGINEERING L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-30 over the pivot ₹485.00; last close ₹399.45, -17.6% from the pivot.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/BLEL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,192). It ranks 1,192 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -20.5%, Nifty 500 +3.6%, Nifty Microcap 250 -3.8%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹399.45 | ₹548.00 | ₹366.00 | 27.1% | ₹435.67 | — | 1,024,282 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹548.00 | 2026-08-20 | ₹548.00 |
| 1st bottom | 2026-08-26 | ₹431.20 |
| middle of the W | 2026-09-08 | ₹485.00 |
| 2nd bottom -3.8% | 2026-09-16 | ₹415.00 |
| Pivot | 2026-09-08 | ₹485.00 |
| Breakout | 2026-09-30 | ₹485.60 |
| Last close | 2026-12-07 | ₹399.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 1 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 1 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | too little history for the stock's usual weekly range | — n/a |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 12.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 24.3% from the peak ₹548.00 (2026-08-20) to the low ₹415.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 24.3% against the Nifty 500's 4.8% over the same weeks: 5.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.3 months, 2026-08-20 to 2026-09-30 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹415.00 (2026-09-16) is -3.8% against the first ₹431.20 (2026-08-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹485.00 (2026-09-08) is 11.5% below the peak ₹548.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹485.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | — | — n/a |
| Pivot and breakout | The stock charges upward from the base. | closed ₹485.60, +0.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-08 | Breakout on 2026-09-30 over the pivot ₹485.00; last close ₹399.45, -17.6% from the pivot — since fallen below the base's last low | no | flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
