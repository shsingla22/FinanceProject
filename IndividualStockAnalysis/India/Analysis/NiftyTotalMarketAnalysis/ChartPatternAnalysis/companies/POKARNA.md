# POKARNA — POKARNA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-22 over the pivot ₹990.00 on volume +253.6% vs normal; last close ₹645.00, -34.8% from the pivot.** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/POKARNA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,130). It ranks 1,130 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -30.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹645.00 | ₹1,146.20 | ₹633.05 | 43.7% | ₹683.04 | ₹819.32 | 159,326 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,146.20 | 2026-02-05 | ₹1,146.20 |
| 1st bottom | 2026-03-23 | ₹791.65 |
| middle of the W | 2026-04-17 | ₹990.00 |
| 2nd bottom -1.4% | 2026-05-29 | ₹780.80 |
| Pivot | 2026-04-17 | ₹990.00 |
| Breakout | 2026-06-22 | ₹1,018.50 |
| Last close | 2026-12-07 | ₹645.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹1,451.65 (2025-02-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 65.5% from ₹692.60 (2026-02-02) to ₹1,146.20 (2026-02-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 6.5%; the stock's usual weekly range 10.8%); ranges 13.4%, 8.6%, 5.5%, 12.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-15) traded 14.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 31.9% from the peak ₹1,146.20 (2026-02-05) to the low ₹780.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 31.9% against the Nifty 500's 13.7% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.5 months, 2026-02-05 to 2026-06-22 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹780.80 (2026-05-29) is -1.4% against the first ₹791.65 (2026-03-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹990.00 (2026-04-17) is 13.6% below the peak ₹1,146.20 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹990.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +253.6% against the 50-day average on 2026-06-22 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,018.50, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-03-25 | Breakout on 2026-06-22 over the pivot ₹990.00 on volume +253.6% vs normal; last close ₹645.00, -34.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth |
| Double bottom | 2026-04-17 | Breakout on 2026-06-15 over the pivot ₹862.50 on volume +147.3% vs normal; last close ₹645.00, -25.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
