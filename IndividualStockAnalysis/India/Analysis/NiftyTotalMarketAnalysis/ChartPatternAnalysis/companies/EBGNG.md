# EBGNG — GNG ELECTRONICS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-19 over the pivot ₹464.75 on volume +206.9% vs normal; last close ₹514.25, +10.7% from the pivot.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/EBGNG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 670). Its size segment is the Nifty Microcap 250. Over the last year: the stock +58.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹514.25 | ₹775.85 | ₹239.00 | 33.7% | ₹594.56 | ₹578.77 | 979,302 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹484.80 | 2026-05-06 | ₹484.80 |
| 1st bottom | 2026-05-11 | ₹411.00 |
| middle of the W | 2026-05-22 | ₹464.75 |
| 2nd bottom -5.1% | 2026-06-10 | ₹390.00 |
| Pivot | 2026-05-22 | ₹464.75 |
| Breakout | 2026-06-19 | ₹501.95 |
| Last close | 2026-12-07 | ₹514.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 102.8% from ₹239.00 (2026-01-27) to ₹484.80 (2026-05-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 15.0%, 13.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 59.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-06-19); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 19.6% from the peak ₹484.80 (2026-05-06) to the low ₹390.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 19.6% against the Nifty 500's 4.5% over the same weeks: 4.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.4 months, 2026-05-06 to 2026-06-19 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹390.00 (2026-06-10) is -5.1% against the first ₹411.00 (2026-05-11) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹464.75 (2026-05-22) is 4.1% below the peak ₹484.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹464.75 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +206.9% against the 50-day average on 2026-06-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹501.95, +8.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-06 | Breakout on 2026-06-19 over the pivot ₹484.80 on volume +206.9% vs normal; last close ₹514.25, +6.1% from the pivot | no | flat depth |
| Ascending base | 2025-12-26 | Breakout on 2026-03-24 over the pivot ₹389.00 on volume +15.7% vs normal; last close ₹514.25, +32.2% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
