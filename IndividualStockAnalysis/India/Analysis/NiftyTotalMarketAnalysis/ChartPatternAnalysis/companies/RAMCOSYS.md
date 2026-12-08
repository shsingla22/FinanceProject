# RAMCOSYS — RAMCO SYSTEMS LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-03 over the pivot ₹612.00 on volume +309.0% vs normal; last close ₹598.55, -2.2% from the pivot.** Does not qualify — fails clear uptrend, vs market.

![weekly chart with the general market](../charts/RAMCOSYS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,150). It ranks 1,150 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +6.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹598.55 | ₹967.50 | ₹342.10 | 38.1% | ₹556.76 | ₹594.17 | 84,506 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹620.00 | 2026-09-07 | ₹620.00 |
| 1st bottom | 2026-09-16 | ₹543.95 |
| middle of the W | 2026-09-23 | ₹612.00 |
| 2nd bottom -3.1% | 2026-10-01 | ₹526.90 |
| Pivot | 2026-09-23 | ₹612.00 |
| Breakout | 2026-12-03 | ₹613.90 |
| Last close | 2026-12-07 | ₹598.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 35.9% under the year's high ₹967.50 (2026-07-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 81.2% from ₹342.10 (2026-03-30) to ₹620.00 (2026-09-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 7.5%; the stock's usual weekly range 12.5%); ranges 13.2%, 10.6%, 7.0%, 7.5%, 17.5%, 11.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 49.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27, 2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.0% from the peak ₹620.00 (2026-09-07) to the low ₹526.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.0% against the Nifty 500's 5.6% over the same weeks: 2.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.9 months, 2026-09-07 to 2026-12-03 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹526.90 (2026-10-01) is -3.1% against the first ₹543.95 (2026-09-16) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹612.00 (2026-09-23) is 1.3% below the peak ₹620.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹612.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +309.0% against the 50-day average on 2026-12-03 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹613.90, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-05 | Breakout on 2026-06-24 over the pivot ₹591.60 on volume +1612.2% vs normal; last close ₹598.55, +1.2% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Flat base | 2026-04-15 | Breakout on 2026-05-22 over the pivot ₹449.00 on volume +2906.3% vs normal; last close ₹598.55, +33.3% from the pivot | no | clear uptrend, flat depth, sideways |
| Ascending base | 2025-07-24 | Breakout on 2026-02-03 over the pivot ₹499.50 on volume +654.5% vs normal; last close ₹598.55, +19.8% from the pivot | no | clear uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-11-06 | Breakout on 2025-12-11 over the pivot ₹641.75 on volume +399.8% vs normal; last close ₹598.55, -6.7% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
