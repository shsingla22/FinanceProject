# DCMSHRIRAM — DCM Shriram Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 274 sessions; pivot ₹1,325.00 is 49.0% above the last close ₹889.40.** Does not qualify — fails vs market, base length, second bottom.

![weekly chart with the general market](../charts/DCMSHRIRAM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -26.3%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹889.40 | ₹1,325.00 | ₹865.00 | 32.9% | ₹914.98 | ₹987.99 | 114,907 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,409.00 | 2025-10-29 | ₹1,409.00 |
| 1st bottom | 2026-03-09 | ₹945.10 |
| middle of the W | 2026-05-06 | ₹1,325.00 |
| 2nd bottom +2.5% | 2026-08-13 | ₹969.10 |
| Pivot | 2026-05-06 | ₹1,325.00 |
| Last close | 2026-12-07 | ₹889.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 6.2% under the year's high ₹1,502.30 (2025-07-24); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 56.1% from ₹902.60 (2025-03-04) to ₹1,409.00 (2025-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 5.4%, 3.1%, 3.2%, 2.6%, 5.2%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-02-27) traded 17.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 7 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-21, 2026-10-09, 2026-10-16); 2 such down week(s) (2026-04-24, 2026-05-15) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 32.9% from the peak ₹1,409.00 (2025-10-29) to the low ₹945.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 32.9% against the Nifty 500's 8.5% over the same weeks: 3.9x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 13.3 months, 2025-10-29 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹969.10 (2026-08-13) is +2.5% against the first ₹945.10 (2026-03-09) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,325.00 (2026-05-06) is 6.0% below the peak ₹1,409.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,325.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-05 | Second base forming for 44 sessions; pivot ₹1,153.90 is 29.7% above the last close ₹889.40 | no | clear uptrend, prior uptrend, on top |
| Double bottom | 2026-08-24 | Breakout on 2026-10-05 over the pivot ₹1,008.90 on volume +550.3% vs normal; last close ₹889.40, -11.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-06 over the pivot ₹1,266.70 on volume +197.4% vs normal; last close ₹889.40, -29.8% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-03 | Breakout on 2026-03-25 over the pivot ₹1,097.90 on volume +1.6% vs normal; last close ₹889.40, -19.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
