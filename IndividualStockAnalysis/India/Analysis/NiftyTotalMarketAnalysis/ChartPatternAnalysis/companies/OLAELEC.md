# OLAELEC — Ola Electric Mobility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 50 sessions; pivot ₹37.47 is 16.1% above the last close ₹32.27.** Does not qualify — fails clear uptrend, vs market, base length, middle.

![weekly chart with the general market](../charts/OLAELEC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹32.27 | ₹49.05 | ₹22.25 | 34.2% | ₹33.34 | ₹37.72 | 95,385,067 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹44.55 | 2026-09-24 | ₹44.55 |
| 1st bottom | 2026-10-26 | ₹29.18 |
| middle of the W | 2026-10-28 | ₹37.47 |
| 2nd bottom -1.9% | 2026-12-03 | ₹28.63 |
| Pivot | 2026-10-28 | ₹37.47 |
| Last close | 2026-12-07 | ₹32.27 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.7% under the year's high ₹59.94 (2025-09-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.2% from ₹22.25 (2026-03-16) to ₹44.55 (2026-09-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 6.4%; the stock's usual weekly range 10.6%); ranges 17.5%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 25.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 35.7% from the peak ₹44.55 (2026-09-24) to the low ₹28.63 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.7% against the Nifty 500's 5.2% over the same weeks: 6.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.4 months, 2026-09-24 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹28.63 (2026-12-03) is -1.9% against the first ₹29.18 (2026-10-26) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹37.47 (2026-10-28) is 15.9% below the peak ₹44.55 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹37.47 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-05 | Breakout on 2026-09-24 over the pivot ₹42.25 on volume +534.9% vs normal; last close ₹32.27, -23.6% from the pivot | no | clear uptrend, vs market, base length |
| Double bottom | 2026-08-31 | Breakout on 2026-09-23 over the pivot ₹40.51 on volume +646.2% vs normal; last close ₹32.27, -20.3% from the pivot | no | clear uptrend, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
