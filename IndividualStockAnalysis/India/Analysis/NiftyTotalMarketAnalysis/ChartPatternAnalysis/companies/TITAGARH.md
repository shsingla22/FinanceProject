# TITAGARH — Titagarh Rail Systems Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-09-04 over the pivot ₹869.90 on volume +652.4% vs normal; last close ₹730.55, -16.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, vs market, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/TITAGARH.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -11.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹730.55 | ₹971.00 | ₹568.70 | 24.8% | ₹723.03 | ₹802.53 | 802,365 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹971.00 | 2026-06-18 | ₹971.00 |
| 1st bottom | 2026-07-08 | ₹813.70 |
| middle of the W | 2026-07-15 | ₹889.80 |
| 2nd bottom -2.7% | 2026-07-24 | ₹792.00 |
| Pivot | 2026-08-13 | ₹869.90 |
| Breakout | 2026-09-04 | ₹871.85 |
| Last close | 2026-12-07 | ₹730.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 70.7% from ₹568.70 (2026-03-30) to ₹971.00 (2026-06-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 3.9%, 5.3%, 5.3%, 6.1%, 5.0%, 9.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 49.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.4% from the peak ₹971.00 (2026-06-18) to the low ₹792.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.4% against the Nifty 500's 2.2% over the same weeks: 8.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-06-18 to 2026-09-04 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹792.00 (2026-07-24) is -2.7% against the first ₹813.70 (2026-07-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹889.80 (2026-07-15) is 8.4% below the peak ₹971.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹869.90 (2026-08-13) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 16 sessions (3.2 weeks) from 2026-08-13 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹812.70 on 2026-08-17, made in its first days — no later undercut | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 46.6% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹812.70 against the base's midpoint ₹881.50 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹812.70 against the 10-week average ₹852.82 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 6.6% from the pivot ₹869.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +652.4% against the 50-day average on 2026-09-04 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹871.85, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-05-05 | Breakout on 2026-06-16 over the pivot ₹890.65 on volume -16.0% vs normal; last close ₹730.55, -18.0% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
