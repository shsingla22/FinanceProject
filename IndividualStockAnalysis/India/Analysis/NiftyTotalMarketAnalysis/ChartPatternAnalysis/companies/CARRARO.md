# CARRARO — CARRARO INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-12-07 over the pivot ₹609.90 on volume +2528.1% vs normal; last close ₹647.20, +6.1% from the pivot.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/CARRARO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,014). It ranks 1,014 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +16.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹647.20 | ₹667.55 | ₹416.00 | 3.0% | ₹511.83 | ₹531.41 | 537,715 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹667.40 | 2026-05-27 | ₹667.40 |
| 1st bottom | 2026-06-11 | ₹500.25 |
| middle of the W | 2026-06-23 | ₹609.90 |
| 2nd bottom -1.6% | 2026-08-11 | ₹492.25 |
| Pivot | 2026-06-23 | ₹609.90 |
| Breakout | 2026-12-07 | ₹647.20 |
| Last close | 2026-12-07 | ₹647.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 0.0% under the year's high ₹667.55 (2026-04-16); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 66.4% from ₹401.05 (2025-06-20) to ₹667.40 (2026-05-27) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 9.6%, 7.4%, 4.8%, 6.7%, 9.2%, 21.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 21.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 26.2% from the peak ₹667.40 (2026-05-27) to the low ₹492.25 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 26.2% against the Nifty 500's 3.7% over the same weeks: 7.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 6.4 months, 2026-05-27 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹492.25 (2026-08-11) is -1.6% against the first ₹500.25 (2026-06-11) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹609.90 (2026-06-23) is 8.6% below the peak ₹667.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹609.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +2528.1% against the 50-day average on 2026-12-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹647.20, +6.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-31 | Breakout on 2026-12-02 over the pivot ₹514.95 on volume +131.6% vs normal; last close ₹647.20, +25.7% from the pivot | no | clear uptrend |
| Flat base | 2026-11-05 | Breakout on 2026-12-02 over the pivot ₹514.95 on volume +131.6% vs normal; last close ₹647.20, +25.7% from the pivot | no | clear uptrend, prior uptrend, flat length |
| Double bottom | 2026-06-23 | Breakout on 2026-08-28 over the pivot ₹554.85 on volume +335.5% vs normal; last close ₹647.20, +16.6% from the pivot | no | vs market, base length, upper half, above 10wk, no wedge |
| Flat base | 2025-12-03 | Breakout on 2026-02-09 over the pivot ₹573.70 on volume +275.7% vs normal; last close ₹647.20, +12.8% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2025-12-03 | Breakout on 2026-01-06 over the pivot ₹560.85 on volume +56.4% vs normal; last close ₹647.20, +15.4% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
