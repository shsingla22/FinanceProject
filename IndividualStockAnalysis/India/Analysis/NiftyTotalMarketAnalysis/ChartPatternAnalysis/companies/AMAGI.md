# AMAGI — AMAGI MEDIA LABS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 52 sessions; pivot ₹611.75 is 9.4% above the last close ₹559.25.** Does not qualify — fails clear uptrend, base length, upper half, above 10wk, no wedge, handle drop.

![weekly chart with the general market](../charts/AMAGI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 531). Its size segment is the Nifty Microcap 250. Over the last year: the stock +60.6%, Nifty 500 +6.1%, Nifty Microcap 250 +21.7%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹559.25 | ₹727.40 | ₹310.20 | 23.1% | ₹560.58 | ₹548.36 | 296,047 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹603.85 | 2026-09-22 | ₹603.85 |
| 1st bottom | 2026-10-01 | ₹531.20 |
| middle of the W | 2026-10-15 | ₹579.00 |
| 2nd bottom -2.6% | 2026-10-26 | ₹517.50 |
| Pivot | 2026-11-05 | ₹611.75 |
| Last close | 2026-12-07 | ₹559.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.0% under the year's high ₹727.40 (2026-08-13) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.7% from ₹310.20 (2026-04-07) to ₹603.85 (2026-09-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 7.0%; the stock's usual weekly range 11.7%); ranges 13.4%, 6.2%, 6.9%, 5.0%, 9.7%, 3.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 14.3% from the peak ₹603.85 (2026-09-22) to the low ₹517.50 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 14.3% against the Nifty 500's 6.6% over the same weeks: 2.2x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.5 months, 2026-09-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹517.50 (2026-10-26) is -2.6% against the first ₹531.20 (2026-10-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹579.00 (2026-10-15) is 4.1% below the peak ₹603.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹611.75 (2026-11-05) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹535.05 on 2026-11-11, 3.6% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 57.9% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹535.05 against the base's midpoint ₹560.67 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹535.05 against the 10-week average ₹559.94 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows rising, highs rising | ❌ **fail** |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 12.5% from the pivot ₹611.75 | ❌ **fail** |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-22 | Flat base forming for 52 sessions; pivot ₹611.75 is 9.4% above the last close ₹559.25 | no | clear uptrend, flat depth |
| Base on top of base | 2026-06-22 | Breakout on 2026-07-16 over the pivot ₹595.00 on volume +39.1% vs normal; last close ₹559.25, -6.0% from the pivot | no | short advance, second length, market new lows, breakout volume |
| Double bottom | 2026-05-06 | Breakout on 2026-06-17 over the pivot ₹438.80 on volume +1780.8% vs normal; last close ₹559.25, +27.4% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-05-05 | Breakout on 2026-06-17 over the pivot ₹450.80 on volume +1780.8% vs normal; last close ₹559.25, +24.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Cup with handle | 2026-02-19 | Breakout on 2026-04-28 over the pivot ₹389.00 on volume +199.2% vs normal; last close ₹559.25, +43.8% from the pivot | no | rounded, base length, shakeout, upper half, above 10wk, no wedge |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
