# PANAMAPET — PANAMA PETROCHEM LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 80 sessions; pivot ₹551.85 is 27.5% above the last close ₹432.95.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/PANAMAPET.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,033). It ranks 1,033 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +45.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹432.95 | ₹599.60 | ₹229.00 | 27.8% | ₹449.12 | ₹444.70 | 263,075 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹599.60 | 2026-08-12 | ₹599.60 |
| 1st bottom | 2026-09-16 | ₹436.85 |
| middle of the W | 2026-10-07 | ₹551.85 |
| 2nd bottom +1.5% | 2026-10-23 | ₹443.60 |
| Pivot | 2026-10-07 | ₹551.85 |
| Last close | 2026-12-07 | ₹432.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 161.8% from ₹229.00 (2026-03-30) to ₹599.60 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 11.4%, 3.3%, 8.8%, 8.6%, 7.8%, 4.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 18.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 27.1% from the peak ₹599.60 (2026-08-12) to the low ₹436.85 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 27.1% against the Nifty 500's 5.0% over the same weeks: 5.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.8 months, 2026-08-12 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹443.60 (2026-10-23) is +1.5% against the first ₹436.85 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹551.85 (2026-10-07) is 8.0% below the peak ₹599.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹551.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-09 | Breakout on 2026-10-07 over the pivot ₹509.90 on volume +193.6% vs normal; last close ₹432.95, -15.1% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Cup with handle | 2026-06-22 | Breakout on 2026-08-10 over the pivot ₹518.50 on volume -53.0% vs normal; last close ₹432.95, -16.5% from the pivot | no | vs market, base length, upper half, no wedge, handle drop, breakout volume |
| High tight flag | 2026-06-22 | Breakout on 2026-08-10 over the pivot ₹518.50 on volume -53.0% vs normal; last close ₹432.95, -16.5% from the pivot | no | pole gain, breakout volume |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-10 over the pivot ₹370.15 on volume +8657.9% vs normal; last close ₹432.95, +17.0% from the pivot | no | clear uptrend, prior uptrend, short advance, second length, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-06 over the pivot ₹289.95 on volume +201.4% vs normal; last close ₹432.95, +49.3% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, no wedge |
| Base on top of base | 2026-04-07 | Breakout on 2026-05-06 over the pivot ₹289.95 on volume +201.4% vs normal; last close ₹432.95, +49.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-02-10 | Breakout on 2026-04-07 over the pivot ₹273.80 on volume +782.8% vs normal; last close ₹432.95, +58.1% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, upper half, above 10wk, handle drop |
| Cup with handle | 2025-11-11 | Breakout on 2026-01-01 over the pivot ₹297.10 on volume +1849.4% vs normal; last close ₹432.95, +45.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
