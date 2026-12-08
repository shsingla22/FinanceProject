# SHILCTECH — SHILCHAR TECHNOLOGIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-31 over the pivot ₹4,564.70 on volume -20.2% vs normal; last close ₹3,257.20, -28.6% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length, breakout volume.

![weekly chart with the general market](../charts/SHILCTECH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 865). It ranks 865 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,257.20 | ₹5,399.00 | ₹2,852.50 | 39.7% | ₹3,473.44 | ₹3,974.19 | 21,544 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,779.90 | 2026-06-19 | ₹4,779.90 |
| 1st bottom | 2026-07-08 | ₹4,205.00 |
| middle of the W | 2026-07-13 | ₹4,564.70 |
| 2nd bottom -2.6% | 2026-07-24 | ₹4,096.30 |
| Pivot | 2026-07-13 | ₹4,564.70 |
| Breakout | 2026-07-31 | ₹4,580.50 |
| Last close | 2026-12-07 | ₹3,257.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 11.5% under the year's high ₹5,399.00 (2026-04-28) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.6% from ₹2,852.50 (2026-01-27) to ₹4,779.90 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.1%; the stock's usual weekly range 10.1%); ranges 9.9%, 9.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 76.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.3% from the peak ₹4,779.90 (2026-06-19) to the low ₹4,096.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 2.2% over the same weeks: 6.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.4 months, 2026-06-19 to 2026-07-31 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,096.30 (2026-07-24) is -2.6% against the first ₹4,205.00 (2026-07-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹4,564.70 (2026-07-13) is 4.5% below the peak ₹4,779.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹4,564.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | -20.2% against the 50-day average on 2026-07-31 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,580.50, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹4,117.90 on volume -27.9% vs normal; last close ₹3,257.20, -20.9% from the pivot | no | base length, breakout volume |
| Flat base | 2026-02-10 | Breakout on 2026-04-08 over the pivot ₹4,188.50 on volume -27.9% vs normal; last close ₹3,257.20, -22.2% from the pivot — since fallen below the base's last low | no | flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
