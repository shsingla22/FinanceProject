# BCG — BRIGHTCOM GROUP LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 201 sessions; pivot ₹13.10 is 55.6% above the last close ₹8.42.** Does not qualify — fails clear uptrend, vs market, base length.

![weekly chart with the general market](../charts/BCG.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,193). It ranks 1,193 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -32.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹8.42 | ₹15.10 | ₹7.70 | 44.2% | ₹8.68 | ₹9.49 | 5,093,719 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹15.10 | 2026-02-12 | ₹15.10 |
| 1st bottom | 2026-03-24 | ₹7.97 |
| middle of the W | 2026-06-05 | ₹13.10 |
| 2nd bottom -3.4% | 2026-07-31 | ₹7.70 |
| Pivot | 2026-06-05 | ₹13.10 |
| Last close | 2026-12-07 | ₹8.42 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 31.4% under the year's high ₹22.00 (2025-07-14) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.4% from ₹8.61 (2026-01-27) to ₹15.10 (2026-02-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 9.3%, 9.4%, 8.4%, 8.0%, 6.7%, 4.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-09-11); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 49.0% from the peak ₹15.10 (2026-02-12) to the low ₹7.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 49.0% against the Nifty 500's 13.2% over the same weeks: 3.7x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.8 months, 2026-02-12 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹7.70 (2026-07-31) is -3.4% against the first ₹7.97 (2026-03-24) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹13.10 (2026-06-05) is 13.2% below the peak ₹15.10 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹13.10 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-08 | Right side of the W forming for 61 sessions; pivot ₹9.64 is 14.5% above the last close ₹8.42 | no | clear uptrend, vs market, second bottom |
| Flat base | 2026-11-12 | Flat base forming for 17 sessions; pivot ₹9.64 is 14.5% above the last close ₹8.42 | no | clear uptrend, prior uptrend, flat length, sideways |
| Flat base | 2026-08-10 | Breakout on 2026-09-08 over the pivot ₹10.40 on volume +1162.6% vs normal; last close ₹8.42, -19.0% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Ascending base | 2026-03-27 | Breakout on 2026-06-04 over the pivot ₹11.08 on volume +267.0% vs normal; last close ₹8.42, -24.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Flat base | 2026-04-15 | Breakout on 2026-05-21 over the pivot ₹10.05 on volume -16.6% vs normal; last close ₹8.42, -16.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume |
| Double bottom | 2026-04-15 | Breakout on 2026-05-20 over the pivot ₹9.78 on volume +103.3% vs normal; last close ₹8.42, -13.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
