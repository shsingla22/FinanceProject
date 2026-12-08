# CAMS — Computer Age Management Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-18 over the pivot ₹807.45 on volume +35.8% vs normal; last close ₹727.80, -9.9% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, second bottom, breakout volume.

![weekly chart with the general market](../charts/CAMS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -6.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹727.80 | ₹844.90 | ₹611.40 | 13.9% | ₹704.52 | ₹741.62 | 1,679,052 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹844.90 | 2026-05-08 | ₹844.90 |
| 1st bottom | 2026-05-22 | ₹755.10 |
| middle of the W | 2026-05-29 | ₹807.45 |
| 2nd bottom -4.6% | 2026-06-11 | ₹720.00 |
| Pivot | 2026-05-29 | ₹807.45 |
| Breakout | 2026-06-18 | ₹832.80 |
| Last close | 2026-12-07 | ₹727.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 3.4% under the year's high ₹875.00 (2025-06-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 38.2% from ₹611.40 (2026-03-23) to ₹844.90 (2026-05-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 5.3%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 42.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.8% from the peak ₹844.90 (2026-05-08) to the low ₹720.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.8% against the Nifty 500's 4.3% over the same weeks: 3.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.3 months, 2026-05-08 to 2026-06-18 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹720.00 (2026-06-11) is -4.6% against the first ₹755.10 (2026-05-22) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹807.45 (2026-05-29) is 4.4% below the peak ₹844.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹807.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +35.8% against the 50-day average on 2026-06-18 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹832.80, +3.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹682.00 on volume -4.6% vs normal; last close ₹727.80, +6.7% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
