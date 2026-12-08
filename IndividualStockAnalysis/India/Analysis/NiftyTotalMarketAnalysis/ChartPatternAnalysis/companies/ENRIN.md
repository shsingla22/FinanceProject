# ENRIN — Siemens Energy India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-07 over the pivot ₹3,566.00 on volume +1400.7% vs normal; last close ₹3,285.00, -7.9% from the pivot.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/ENRIN.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +4.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,285.00 | ₹3,968.00 | ₹2,115.00 | 17.2% | ₹3,011.78 | ₹3,299.10 | 703,625 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹3,909.90 | 2026-06-23 | ₹3,909.90 |
| 1st bottom | 2026-07-06 | ₹3,254.10 |
| middle of the W | 2026-07-10 | ₹3,566.00 |
| 2nd bottom -5.5% | 2026-07-30 | ₹3,075.00 |
| Pivot | 2026-07-10 | ₹3,566.00 |
| Breakout | 2026-08-07 | ₹3,648.80 |
| Last close | 2026-12-07 | ₹3,285.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 1.5% under the year's high ₹3,968.00 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 84.9% from ₹2,115.00 (2026-01-23) to ₹3,909.90 (2026-06-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.2%; the stock's usual weekly range 6.9%); ranges 6.2%, 15.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 45.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.4% from the peak ₹3,909.90 (2026-06-23) to the low ₹3,075.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 2.2% over the same weeks: 9.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-06-23 to 2026-08-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹3,075.00 (2026-07-30) is -5.5% against the first ₹3,254.10 (2026-07-06) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹3,566.00 (2026-07-10) is 8.8% below the peak ₹3,909.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹3,566.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +1400.7% against the 50-day average on 2026-08-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,648.80, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2025-11-19 | Breakout on 2026-06-19 over the pivot ₹3,821.00 on volume -17.1% vs normal; last close ₹3,285.00, -14.0% from the pivot — since fallen below the base's last low | no | higher lows, market pullbacks, breakout volume |
| Base on top of base | 2026-04-29 | Breakout on 2026-05-20 over the pivot ₹3,368.00 on volume +806.5% vs normal; last close ₹3,285.00, -2.5% from the pivot | no | clear uptrend, second length, market new lows |
| Flat base | 2026-02-26 | Breakout on 2026-04-20 over the pivot ₹3,056.00 on volume +97.2% vs normal; last close ₹3,285.00, +7.5% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
