# GOKULAGRO — Gokul Agro Resources Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 70 sessions; pivot ₹234.37 is 15.6% above the last close ₹202.67.** Does not qualify — fails vs market, second bottom, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/GOKULAGRO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -6.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹202.67 | ₹259.80 | ₹151.00 | 22.0% | ₹210.57 | ₹219.90 | 310,789 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹259.80 | 2026-08-26 | ₹259.80 |
| 1st bottom | 2026-09-16 | ₹213.01 |
| middle of the W | 2026-09-24 | ₹236.50 |
| 2nd bottom -4.2% | 2026-10-05 | ₹204.10 |
| Pivot | 2026-11-16 | ₹234.37 |
| Last close | 2026-12-07 | ₹202.67 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 72.1% from ₹151.00 (2026-01-27) to ₹259.80 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 7.2%, 4.5%, 10.2%, 6.9%, 2.8%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 43.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 21.4% from the peak ₹259.80 (2026-08-26) to the low ₹204.10 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 21.4% against the Nifty 500's 7.2% over the same weeks: 3.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.4 months, 2026-08-26 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹204.10 (2026-10-05) is -4.2% against the first ₹213.01 (2026-09-16) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹236.50 (2026-09-24) is 9.0% below the peak ₹259.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹234.37 (2026-11-16) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹201.00 on 2026-11-23, 7.2% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 43.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹201.00 against the base's midpoint ₹231.95 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹201.00 against the 10-week average ₹213.13 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 14.2% from the pivot ₹234.37 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-16 | Flat base forming for 15 sessions; pivot ₹234.37 is 15.6% above the last close ₹202.67 | no | flat length, sideways |
| Base on top of base | 2026-03-17 | Breakout on 2026-04-16 over the pivot ₹206.00 on volume -82.1% vs normal; last close ₹202.67, -1.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, breakout volume |
| Flat base | 2026-02-10 | Breakout on 2026-03-17 over the pivot ₹180.00 on volume +13621.4% vs normal; last close ₹202.67, +12.6% from the pivot | no | clear uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
