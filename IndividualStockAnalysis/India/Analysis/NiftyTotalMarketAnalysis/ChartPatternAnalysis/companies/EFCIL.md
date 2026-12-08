# EFCIL — EFC (I) LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 37 sessions; pivot ₹177.57 is 2.6% above the last close ₹173.08.** Does not qualify — fails clear uptrend, prior uptrend, vs market, base length, second bottom.

![weekly chart with the general market](../charts/EFCIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,069). It ranks 1,069 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -35.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹173.08 | ₹312.00 | ₹152.00 | 44.5% | ₹168.26 | ₹181.61 | 333,633 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹185.05 | 2026-10-14 | ₹185.05 |
| 1st bottom | 2026-10-19 | ₹168.00 |
| middle of the W | 2026-10-22 | ₹177.57 |
| 2nd bottom -4.4% | 2026-11-03 | ₹160.64 |
| Pivot | 2026-10-22 | ₹177.57 |
| Last close | 2026-12-07 | ₹173.08 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 44.9% under the year's high ₹335.85 (2025-10-09) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹165.59 (2026-10-09) to ₹185.05 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.6%; the stock's usual weekly range 9.3%); ranges 8.6%, 4.6%, 10.4%, 11.2%, 5.1%, 2.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 27.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.2% from the peak ₹185.05 (2026-10-14) to the low ₹160.64 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.2% against the Nifty 500's 3.8% over the same weeks: 3.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.8 months, 2026-10-14 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹160.64 (2026-11-03) is -4.4% against the first ₹168.00 (2026-10-19) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹177.57 (2026-10-22) is 4.0% below the peak ₹185.05 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹177.57 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-14 | Flat base forming for 37 sessions; pivot ₹185.05 is 6.9% above the last close ₹173.08 | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-07-03 | Breakout on 2026-08-26 over the pivot ₹203.50 on volume +49.2% vs normal; last close ₹173.08, -14.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Double bottom | 2026-04-23 | Breakout on 2026-07-03 over the pivot ₹199.26 on volume +99.4% vs normal; last close ₹173.08, -13.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |
| Flat base | 2026-05-27 | Breakout on 2026-07-03 over the pivot ₹199.26 on volume +99.4% vs normal; last close ₹173.08, -13.1% from the pivot | no | clear uptrend, prior uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
