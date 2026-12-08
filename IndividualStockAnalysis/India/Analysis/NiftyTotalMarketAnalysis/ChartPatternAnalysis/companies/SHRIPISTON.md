# SHRIPISTON — SPR Auto Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 48 sessions; pivot ₹4,540.40 is 8.3% above the last close ₹4,193.80.** Does not qualify — fails vs market, base length, upper half, above 10wk.

![weekly chart with the general market](../charts/SHRIPISTON.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +61.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,193.80 | ₹4,843.00 | ₹2,570.70 | 13.4% | ₹4,299.82 | ₹4,207.93 | 71,162 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹4,843.00 | 2026-09-28 | ₹4,843.00 |
| 1st bottom | 2026-10-08 | ₹4,260.10 |
| middle of the W | 2026-10-19 | ₹4,735.00 |
| 2nd bottom -1.8% | 2026-10-23 | ₹4,182.60 |
| Pivot | 2026-10-29 | ₹4,540.40 |
| Last close | 2026-12-07 | ₹4,193.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 91.7% from ₹2,525.80 (2025-11-06) to ₹4,843.00 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.6%); ranges 5.0%, 2.9%, 3.6%, 6.0%, 8.6%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.6% from the peak ₹4,843.00 (2026-09-28) to the low ₹4,182.60 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.6% against the Nifty 500's 3.8% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.3 months, 2026-09-28 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹4,182.60 (2026-10-23) is -1.8% against the first ₹4,260.10 (2026-10-08) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹4,735.00 (2026-10-19) is 2.2% below the peak ₹4,843.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹4,540.40 (2026-10-29) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 27 sessions (5.4 weeks) from 2026-10-29 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹4,048.00 on 2026-11-30, 3.7% under its first days' low | ✅ pass |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 35.8% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹4,048.00 against the base's midpoint ₹4,512.80 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹4,048.00 against the 10-week average ₹4,331.06 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 10.8% from the pivot ₹4,540.40 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-24 | Flat base forming for 72 sessions; pivot ₹4,843.00 is 15.5% above the last close ₹4,193.80 | no | flat depth |
| Base on top of base | 2026-07-01 | Breakout on 2026-07-21 over the pivot ₹4,421.50 on volume +44.4% vs normal; last close ₹4,193.80, -5.1% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-04-10 | Breakout on 2026-06-18 over the pivot ₹3,788.20 on volume +51.2% vs normal; last close ₹4,193.80, +10.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-02-11 | Breakout on 2026-04-10 over the pivot ₹3,230.00 on volume +420.3% vs normal; last close ₹4,193.80, +29.8% from the pivot | no | base length, second bottom |
| Flat base | 2026-02-11 | Breakout on 2026-04-10 over the pivot ₹3,274.10 on volume +420.3% vs normal; last close ₹4,193.80, +28.1% from the pivot | no | flat depth |
| Base on top of base | 2025-12-08 | Breakout on 2026-01-05 over the pivot ₹3,348.80 on volume -16.2% vs normal; last close ₹4,193.80, +25.2% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
