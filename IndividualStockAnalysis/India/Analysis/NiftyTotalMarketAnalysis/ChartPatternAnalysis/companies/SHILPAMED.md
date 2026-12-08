# SHILPAMED — Shilpa Medicare Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 45 sessions; pivot ₹1,025.00 is 14.4% above the last close ₹896.30.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/SHILPAMED.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +157.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹896.30 | ₹1,095.00 | ₹259.50 | 18.1% | ₹922.95 | ₹794.16 | 860,057 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,095.00 | 2026-10-01 | ₹1,095.00 |
| 1st bottom | 2026-10-22 | ₹820.40 |
| middle of the W | 2026-11-13 | ₹1,025.00 |
| 2nd bottom +0.1% | 2026-11-27 | ₹821.45 |
| Pivot | 2026-11-13 | ₹1,025.00 |
| Last close | 2026-12-07 | ₹896.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 322.0% from ₹259.50 (2026-01-27) to ₹1,095.00 (2026-10-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 7.6%, 8.5%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 77.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.1% from the peak ₹1,095.00 (2026-10-01) to the low ₹820.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.1% against the Nifty 500's 2.6% over the same weeks: 9.5x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-10-01 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹821.45 (2026-11-27) is +0.1% against the first ₹820.40 (2026-10-22) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,025.00 (2026-11-13) is 6.4% below the peak ₹1,095.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,025.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-13 | Flat base forming for 16 sessions; pivot ₹1,025.00 is 14.4% above the last close ₹896.30 | no | flat length, flat depth |
| Cup with handle | 2026-10-01 | Breakout on 2026-11-12 over the pivot ₹979.80 on volume -4.8% vs normal; last close ₹896.30, -8.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-07-14 | Breakout on 2026-08-05 over the pivot ₹655.75 on volume +1407.0% vs normal; last close ₹896.30, +36.7% from the pivot | no | flat length |
| Base on top of base | 2026-05-15 | Breakout on 2026-06-05 over the pivot ₹532.20 on volume +58.4% vs normal; last close ₹896.30, +68.4% from the pivot | no | second length, market new lows |
| Saucer with handle | 2025-08-14 | Breakout on 2026-05-06 over the pivot ₹436.40 on volume +51.7% vs normal; last close ₹896.30, +105.4% from the pivot | no | saucer shallow, rounded, vs market |
| Base on top of base | 2026-04-09 | Breakout on 2026-05-06 over the pivot ₹436.40 on volume +51.7% vs normal; last close ₹896.30, +105.4% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Flat base | 2026-02-09 | Breakout on 2026-04-01 over the pivot ₹365.00 on volume -4.1% vs normal; last close ₹896.30, +145.6% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Double bottom | 2026-02-09 | Breakout on 2026-03-25 over the pivot ₹344.50 on volume +45.6% vs normal; last close ₹896.30, +160.2% from the pivot | no | clear uptrend, depth, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
