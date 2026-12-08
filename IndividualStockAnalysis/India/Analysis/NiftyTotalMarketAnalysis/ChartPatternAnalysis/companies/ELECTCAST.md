# ELECTCAST — Electrosteel Castings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 43 sessions; pivot ₹73.20 is 17.1% above the last close ₹62.49.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/ELECTCAST.png)

**The market around it.** It ranks 883 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -15.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹62.49 | ₹95.90 | ₹60.15 | 34.8% | ₹67.40 | ₹72.91 | 2,644,524 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹80.98 | 2026-10-06 | ₹80.98 |
| 1st bottom | 2026-11-02 | ₹63.13 |
| middle of the W | 2026-11-12 | ₹73.20 |
| 2nd bottom -1.8% | 2026-11-26 | ₹62.00 |
| Pivot | 2026-11-12 | ₹73.20 |
| Last close | 2026-12-07 | ₹62.49 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.2% under the year's high ₹99.00 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 34.6% from ₹60.15 (2026-03-09) to ₹80.98 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 3 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 6.2%, 3.8%, 1.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 23.4% from the peak ₹80.98 (2026-10-06) to the low ₹62.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 23.4% against the Nifty 500's 3.8% over the same weeks: 6.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-06 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹62.00 (2026-11-26) is -1.8% against the first ₹63.13 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹73.20 (2026-11-12) is 9.6% below the peak ₹80.98 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹73.20 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹73.20 is 17.1% above the last close ₹62.49 | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |
| Base on top of base | 2026-04-09 | Breakout on 2026-05-04 over the pivot ₹86.85 on volume +68.2% vs normal; last close ₹62.49, -28.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Flat base | 2026-03-12 | Breakout on 2026-04-09 over the pivot ₹83.58 on volume +78.6% vs normal; last close ₹62.49, -25.2% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
