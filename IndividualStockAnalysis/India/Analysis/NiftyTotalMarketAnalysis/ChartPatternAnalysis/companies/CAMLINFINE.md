# CAMLINFINE — CAMLIN FINE SCIENCES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-06-05 over the pivot ₹132.70 on volume +512.2% vs normal; last close ₹72.24, -45.6% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/CAMLINFINE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,204). It ranks 1,204 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -55.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.24 | ₹192.00 | ₹68.00 | 62.4% | ₹78.91 | ₹105.14 | 800,612 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹140.00 | 2026-05-07 | ₹140.00 |
| 1st bottom | 2026-05-14 | ₹115.91 |
| middle of the W | 2026-05-15 | ₹132.70 |
| 2nd bottom -2.1% | 2026-06-03 | ₹113.50 |
| Pivot | 2026-05-15 | ₹132.70 |
| Breakout | 2026-06-05 | ₹135.08 |
| Last close | 2026-12-07 | ₹72.24 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 58.0% under the year's high ₹333.30 (2025-06-26) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 45.5% from ₹96.21 (2026-03-30) to ₹140.00 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 7.3%; the stock's usual weekly range 12.2%); ranges 19.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 42.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.9% from the peak ₹140.00 (2026-05-07) to the low ₹113.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.9% against the Nifty 500's 3.9% over the same weeks: 4.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.0 months, 2026-05-07 to 2026-06-05 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹113.50 (2026-06-03) is -2.1% against the first ₹115.91 (2026-05-14) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹132.70 (2026-05-15) is 5.2% below the peak ₹140.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹132.70 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +512.2% against the 50-day average on 2026-06-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹135.08, +1.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-04-01 | Breakout on 2026-04-23 over the pivot ₹112.14 on volume +3127.4% vs normal; last close ₹72.24, -35.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-12-12 | Breakout on 2026-02-03 over the pivot ₹166.59 on volume +203.5% vs normal; last close ₹72.24, -56.6% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
