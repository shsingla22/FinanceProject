# BALRAMCHIN — Balrampur Chini Mills Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 74 sessions; pivot ₹736.00 is 6.6% above the last close ₹690.55.** Does not qualify — fails vs market, second bottom, handle length, upper half, above 10wk, handle drop.

![weekly chart with the general market](../charts/BALRAMCHIN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +54.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹690.55 | ₹780.95 | ₹393.55 | 11.6% | ₹663.46 | ₹626.14 | 1,416,510 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹780.95 | 2026-08-20 | ₹780.95 |
| 1st bottom | 2026-08-27 | ₹636.80 |
| middle of the W | 2026-09-08 | ₹742.00 |
| 2nd bottom +2.3% | 2026-09-22 | ₹651.30 |
| Pivot | 2026-10-14 | ₹736.00 |
| Last close | 2026-12-07 | ₹690.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 98.4% from ₹393.55 (2026-01-21) to ₹780.95 (2026-08-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 16.5%, 4.1%, 6.8%, 10.5%, 10.7%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 19.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-12-04); 1 such down week(s) (2026-08-28) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 18.5% from the peak ₹780.95 (2026-08-20) to the low ₹636.80 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 18.5% against the Nifty 500's 0.5% over the same weeks: 33.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.6 months, 2026-08-20 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹651.30 (2026-09-22) is +2.3% against the first ₹636.80 (2026-08-27) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹742.00 (2026-09-08) is 5.0% below the peak ₹780.95 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹736.00 (2026-10-14) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 37 sessions (7.4 weeks) from 2026-10-14 | ❌ **fail** |
| Handle · core | The handle has a downward shakeout. | low ₹580.70 on 2026-11-02, 17.5% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 8.5% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹580.70 against the base's midpoint ₹708.88 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹580.70 against the 10-week average ₹661.80 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 21.1% from the pivot ₹736.00 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-14 | Breakout on 2026-12-01 over the pivot ₹691.40 on volume -7.4% vs normal; last close ₹690.55, -0.1% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-11-05 | Breakout on 2026-12-01 over the pivot ₹691.40 on volume -7.4% vs normal; last close ₹690.55, -0.1% from the pivot | no | clear uptrend, flat length, breakout volume |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-20 over the pivot ₹669.40 on volume +4623.3% vs normal; last close ₹690.55, +3.2% from the pivot | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-04-22 | Breakout on 2026-07-13 over the pivot ₹579.60 on volume +279.6% vs normal; last close ₹690.55, +19.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Ascending base | 2026-04-23 | Breakout on 2026-07-06 over the pivot ₹570.00 on volume -2.0% vs normal; last close ₹690.55, +21.1% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, breakout volume |
| Base on top of base | 2026-03-11 | Breakout on 2026-04-22 over the pivot ₹527.00 on volume +175.6% vs normal; last close ₹690.55, +31.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Ascending base | 2025-12-18 | Breakout on 2026-04-20 over the pivot ₹514.00 on volume +206.7% vs normal; last close ₹690.55, +34.3% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Flat base | 2025-10-29 | Breakout on 2026-03-04 over the pivot ₹481.00 on volume +2234.1% vs normal; last close ₹690.55, +43.6% from the pivot | no | clear uptrend, prior uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
