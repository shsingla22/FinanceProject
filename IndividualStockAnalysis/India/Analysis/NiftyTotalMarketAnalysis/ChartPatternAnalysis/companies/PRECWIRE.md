# PRECWIRE — PRECISION WIRES INDIA LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 67 sessions; pivot ₹447.45 is 12.5% above the last close ₹397.60.** Does not qualify — fails vs market.

![weekly chart with the general market](../charts/PRECWIRE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 609). Its size segment is the Nifty Microcap 250. Over the last year: the stock +61.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹397.60 | ₹524.90 | ₹210.01 | 24.2% | ₹412.59 | ₹424.26 | 511,413 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹524.90 | 2026-08-31 | ₹524.90 |
| 1st bottom | 2026-10-23 | ₹378.35 |
| middle of the W | 2026-11-09 | ₹447.45 |
| 2nd bottom -3.4% | 2026-11-27 | ₹365.50 |
| Pivot | 2026-11-09 | ₹447.45 |
| Last close | 2026-12-07 | ₹397.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 208.5% from ₹170.15 (2025-08-29) to ₹524.90 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 9.2%, 9.4%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 30.4% from the peak ₹524.90 (2026-08-31) to the low ₹365.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 30.4% against the Nifty 500's 8.6% over the same weeks: 3.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.2 months, 2026-08-31 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹365.50 (2026-11-27) is -3.4% against the first ₹378.35 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹447.45 (2026-11-09) is 14.8% below the peak ₹524.90 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹447.45 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-09 | Flat base forming for 19 sessions; pivot ₹447.45 is 12.5% above the last close ₹397.60 | no | clear uptrend, flat length, flat depth |
| Base on top of base | 2026-08-13 | Breakout on 2026-08-28 over the pivot ₹474.90 on volume +1611.6% vs normal; last close ₹397.60, -16.3% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Double bottom | 2026-05-25 | Breakout on 2026-08-13 over the pivot ₹449.10 on volume +1680.6% vs normal; last close ₹397.60, -11.5% from the pivot | no | vs market, base length, second bottom |
| Cup with handle | 2026-03-10 | Breakout on 2026-04-09 over the pivot ₹319.95 on volume +14.2% vs normal; last close ₹397.60, +24.3% from the pivot | no | vs market, base length, shakeout, upper half, breakout volume |
| Double bottom | 2025-11-13 | Breakout on 2026-02-12 over the pivot ₹269.00 on volume +67.3% vs normal; last close ₹397.60, +47.8% from the pivot | no | vs market, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
