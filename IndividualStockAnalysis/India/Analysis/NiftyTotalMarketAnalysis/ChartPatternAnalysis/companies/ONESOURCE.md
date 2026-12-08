# ONESOURCE — Onesource Specialty Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-29 over the pivot ₹1,740.00 on volume -27.4% vs normal; last close ₹1,436.70, -17.4% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, breakout volume.

![weekly chart with the general market](../charts/ONESOURCE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -10.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,436.70 | ₹1,917.80 | ₹1,057.00 | 25.1% | ₹1,504.08 | ₹1,584.24 | 551,082 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,917.80 | 2026-05-18 | ₹1,917.80 |
| 1st bottom | 2026-06-24 | ₹1,532.00 |
| middle of the W | 2026-07-03 | ₹1,740.00 |
| 2nd bottom -1.7% | 2026-07-10 | ₹1,506.10 |
| Pivot | 2026-07-03 | ₹1,740.00 |
| Breakout | 2026-07-29 | ₹1,749.70 |
| Last close | 2026-12-07 | ₹1,436.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.7% under the year's high ₹2,248.00 (2025-06-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 81.4% from ₹1,057.00 (2026-01-30) to ₹1,917.80 (2026-05-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 13.1%, 5.3%, 9.1%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 58.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-07-10) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.5% from the peak ₹1,917.80 (2026-05-18) to the low ₹1,506.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.5% against the Nifty 500's 3.7% over the same weeks: 5.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-05-18 to 2026-07-29 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,506.10 (2026-07-10) is -1.7% against the first ₹1,532.00 (2026-06-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,740.00 (2026-07-03) is 9.3% below the peak ₹1,917.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,740.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -27.4% against the 50-day average on 2026-07-29 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,749.70, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
