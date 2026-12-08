# KOLTEPATIL — KOLTE PATIL DEV. LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 81 sessions; pivot ₹484.90 is 1.4% above the last close ₹478.15.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/KOLTEPATIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 930). It ranks 930 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +26.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹478.15 | ₹554.60 | ₹292.25 | 13.8% | ₹449.43 | ₹420.48 | 168,491 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹554.60 | 2026-08-11 | ₹554.60 |
| 1st bottom | 2026-09-01 | ₹432.65 |
| middle of the W | 2026-09-10 | ₹484.90 |
| 2nd bottom -4.5% | 2026-09-16 | ₹413.20 |
| Pivot | 2026-09-10 | ₹484.90 |
| Last close | 2026-12-07 | ₹478.15 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 89.8% from ₹292.25 (2026-03-30) to ₹554.60 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.9%; the stock's usual weekly range 6.5%); ranges 11.4%, 3.7%, 8.5%, 6.6%, 5.8%, 8.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 8.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.5% from the peak ₹554.60 (2026-08-11) to the low ₹413.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.5% against the Nifty 500's 5.1% over the same weeks: 5.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.9 months, 2026-08-11 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹413.20 (2026-09-16) is -4.5% against the first ₹432.65 (2026-09-01) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹484.90 (2026-09-10) is 12.6% below the peak ₹554.60 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹484.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Breakout on 2026-12-07 over the pivot ₹469.40 on volume +257.9% vs normal; last close ₹478.15, +1.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-09-10 | Flat base forming for 59 sessions; pivot ₹494.95 is 3.5% above the last close ₹478.15 | no | clear uptrend, flat depth |
| Flat base | 2026-04-20 | Breakout on 2026-08-06 over the pivot ₹408.00 on volume +1814.3% vs normal; last close ₹478.15, +17.2% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-07-13 | Breakout on 2026-08-06 over the pivot ₹405.60 on volume +1814.3% vs normal; last close ₹478.15, +17.9% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-05-22 | Breakout on 2026-07-13 over the pivot ₹384.40 on volume +711.0% vs normal; last close ₹478.15, +24.4% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-04-20 | Breakout on 2026-07-13 over the pivot ₹384.40 on volume +711.0% vs normal; last close ₹478.15, +24.4% from the pivot (another base of the same kind, from 2026-05-22, broke out the same day) | no | clear uptrend, vs market, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
