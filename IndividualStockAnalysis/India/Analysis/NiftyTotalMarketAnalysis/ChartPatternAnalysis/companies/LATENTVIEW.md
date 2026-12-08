# LATENTVIEW — Latent View Analytics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-05-19 over the pivot ₹322.10 on volume +188.3% vs normal; last close ₹199.96, -37.9% from the pivot.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/LATENTVIEW.png)

**The market around it.** It ranks 831 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -58.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹199.96 | ₹517.50 | ₹183.00 | 61.4% | ₹210.49 | ₹261.88 | 703,994 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹323.65 | 2026-04-16 | ₹323.65 |
| 1st bottom | 2026-04-24 | ₹286.50 |
| middle of the W | 2026-05-08 | ₹322.10 |
| 2nd bottom -3.2% | 2026-05-14 | ₹277.30 |
| Pivot | 2026-05-08 | ₹322.10 |
| Breakout | 2026-05-19 | ₹325.25 |
| Last close | 2026-12-07 | ₹199.96 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 37.5% under the year's high ₹517.50 (2025-12-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.5% from ₹248.00 (2026-03-23) to ₹323.65 (2026-04-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 12.9%, 14.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-30) traded 23.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.3% from the peak ₹323.65 (2026-04-16) to the low ₹277.30 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 3.9% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-04-16 to 2026-05-19 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹277.30 (2026-05-14) is -3.2% against the first ₹286.50 (2026-04-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹322.10 (2026-05-08) is 0.5% below the peak ₹323.65 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹322.10 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +188.3% against the 50-day average on 2026-05-19 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹325.25, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-04-16 | Breakout on 2026-05-19 over the pivot ₹323.65 on volume +188.3% vs normal; last close ₹199.96, -38.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
