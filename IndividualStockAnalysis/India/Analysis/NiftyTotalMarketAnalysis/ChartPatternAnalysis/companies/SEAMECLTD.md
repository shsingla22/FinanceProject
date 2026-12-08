# SEAMECLTD — SEAMEC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 58 sessions; pivot ₹1,656.00 is 17.2% above the last close ₹1,413.30.** Does not qualify — fails vs market, second bottom, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/SEAMECLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 892). It ranks 892 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +47.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,413.30 | ₹1,849.00 | ₹949.05 | 23.6% | ₹1,527.11 | ₹1,554.97 | 40,289 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,849.00 | 2026-09-11 | ₹1,849.00 |
| 1st bottom | 2026-10-05 | ₹1,552.40 |
| middle of the W | 2026-10-15 | ₹1,716.70 |
| 2nd bottom -5.2% | 2026-10-23 | ₹1,471.90 |
| Pivot | 2026-11-03 | ₹1,656.00 |
| Last close | 2026-12-07 | ₹1,413.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 139.6% from ₹771.75 (2025-11-10) to ₹1,849.00 (2026-09-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 14.7%, 9.2%, 7.8%, 9.1%, 12.2%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 36.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 20.4% from the peak ₹1,849.00 (2026-09-11) to the low ₹1,471.90 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 20.4% against the Nifty 500's 6.6% over the same weeks: 3.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.9 months, 2026-09-11 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,471.90 (2026-10-23) is -5.2% against the first ₹1,552.40 (2026-10-05) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,716.70 (2026-10-15) is 7.2% below the peak ₹1,849.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹1,656.00 (2026-11-03) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-03 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹1,372.00 on 2026-12-04, 7.0% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹1,372.00 against the base's midpoint ₹1,660.45 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹1,372.00 against the 10-week average ₹1,545.25 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 17.1% from the pivot ₹1,656.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹1,656.00 is 17.2% above the last close ₹1,413.30 | no | clear uptrend, flat length, flat depth |
| Base on top of base | 2026-04-02 | Breakout on 2026-09-02 over the pivot ₹1,719.90 on volume +100.6% vs normal; last close ₹1,413.30, -17.8% from the pivot | no | market new lows |
| Base on top of base | 2026-08-05 | Breakout on 2026-08-19 over the pivot ₹1,599.00 on volume +66.7% vs normal; last close ₹1,413.30, -11.6% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Double bottom | 2026-05-19 | Breakout on 2026-08-05 over the pivot ₹1,500.00 on volume -11.9% vs normal; last close ₹1,413.30, -5.8% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-02 over the pivot ₹1,487.00 on volume +7.7% vs normal; last close ₹1,413.30, -5.0% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Double bottom | 2026-02-17 | Breakout on 2026-03-25 over the pivot ₹1,382.00 on volume +6.3% vs normal; last close ₹1,413.30, +2.3% from the pivot | no | base length, second bottom, breakout volume |
| Flat base | 2025-12-31 | Breakout on 2026-01-28 over the pivot ₹1,177.80 on volume +16.4% vs normal; last close ₹1,413.30, +20.0% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2025-12-11 | Breakout on 2025-12-31 over the pivot ₹1,085.00 on volume +20.8% vs normal; last close ₹1,413.30, +30.3% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
