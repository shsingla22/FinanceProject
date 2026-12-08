# ARKADE — ARKADE DEVELOPERS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-07 over the pivot ₹127.00 on volume +793.4% vs normal; last close ₹112.03, -11.8% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ARKADE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,121). It ranks 1,121 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -31.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹112.03 | ₹165.70 | ₹92.62 | 32.4% | ₹112.59 | ₹121.08 | 205,440 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹131.00 | 2026-05-04 | ₹131.00 |
| 1st bottom | 2026-05-15 | ₹114.00 |
| middle of the W | 2026-05-27 | ₹127.00 |
| 2nd bottom -3.4% | 2026-06-01 | ₹110.10 |
| Pivot | 2026-05-27 | ₹127.00 |
| Breakout | 2026-07-07 | ₹131.06 |
| Last close | 2026-12-07 | ₹112.03 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 38.7% under the year's high ₹213.69 (2025-07-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.4% from ₹92.62 (2026-03-30) to ₹131.00 (2026-05-04) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 5.8%, 3.7%, 4.5%, 8.4%, 4.0%, 8.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 30.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-10); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 16.0% from the peak ₹131.00 (2026-05-04) to the low ₹110.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 16.0% against the Nifty 500's 3.9% over the same weeks: 4.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.1 months, 2026-05-04 to 2026-07-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹110.10 (2026-06-01) is -3.4% against the first ₹114.00 (2026-05-15) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹127.00 (2026-05-27) is 3.1% below the peak ₹131.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹127.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +793.4% against the 50-day average on 2026-07-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹131.06, +3.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-04 | Breakout on 2026-07-07 over the pivot ₹131.00 on volume +793.4% vs normal; last close ₹112.03, -14.5% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
