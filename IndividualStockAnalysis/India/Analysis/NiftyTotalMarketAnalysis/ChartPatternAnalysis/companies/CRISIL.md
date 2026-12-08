# CRISIL — CRISIL Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-22 over the pivot ₹4,706.20 on volume +237.4% vs normal; last close ₹3,940.40, -16.3% from the pivot.** Does not qualify — fails clear uptrend, depth, base length.

![weekly chart with the general market](../charts/CRISIL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -12.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,940.40 | ₹4,872.70 | ₹3,686.00 | 19.1% | ₹4,294.46 | ₹4,313.22 | 56,486 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,872.00 | 2026-09-04 | ₹4,872.00 |
| 1st bottom | 2026-09-16 | ₹4,494.20 |
| middle of the W | 2026-09-28 | ₹4,706.20 |
| 2nd bottom -3.3% | 2026-10-01 | ₹4,345.00 |
| Pivot | 2026-09-28 | ₹4,706.20 |
| Breakout | 2026-10-22 | ₹4,777.20 |
| Last close | 2026-12-07 | ₹3,940.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.8% under the year's high ₹5,115.00 (2025-09-17); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹3,686.00 (2026-04-02) to ₹4,872.00 (2026-09-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 8.2%, 4.4%, 5.9%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-16) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.8% from the peak ₹4,872.00 (2026-09-04) to the low ₹4,345.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.8% against the Nifty 500's 6.0% over the same weeks: 1.8x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.6 months, 2026-09-04 to 2026-10-22 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,345.00 (2026-10-01) is -3.3% against the first ₹4,494.20 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹4,706.20 (2026-09-28) is 3.4% below the peak ₹4,872.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹4,706.20 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +237.4% against the 50-day average on 2026-10-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,777.20, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-22 | Breakout on 2026-08-06 over the pivot ₹4,540.00 on volume +47.2% vs normal; last close ₹3,940.40, -13.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2025-10-28 | Breakout on 2026-07-22 over the pivot ₹4,463.90 on volume +767.5% vs normal; last close ₹3,940.40, -11.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom |
| Double bottom | 2026-04-21 | Breakout on 2026-07-22 over the pivot ₹4,379.50 on volume +767.5% vs normal; last close ₹3,940.40, -10.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, second bottom |
| Flat base | 2026-04-21 | Breakout on 2026-07-22 over the pivot ₹4,463.90 on volume +767.5% vs normal; last close ₹3,940.40, -11.7% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
