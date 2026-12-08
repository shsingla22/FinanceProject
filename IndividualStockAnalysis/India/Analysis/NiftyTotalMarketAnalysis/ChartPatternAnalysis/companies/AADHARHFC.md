# AADHARHFC — Aadhar Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 32 sessions; pivot ₹433.60 is 3.8% above the last close ₹417.65.** Does not qualify — fails clear uptrend, prior uptrend, depth, vs market, base length, shakeout, upper half, above 10wk.

![weekly chart with the general market](../charts/AADHARHFC.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹417.65 | ₹563.00 | ₹409.00 | 25.8% | ₹429.73 | ₹468.59 | 335,913 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹462.85 | 2026-10-22 | ₹462.85 |
| 1st bottom | 2026-11-02 | ₹416.05 |
| middle of the W | 2026-11-05 | ₹448.80 |
| 2nd bottom -1.7% | 2026-11-23 | ₹409.00 |
| Pivot | 2026-11-25 | ₹433.60 |
| Last close | 2026-12-07 | ₹417.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.8% under the year's high ₹563.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.3% from ₹427.30 (2026-09-29) to ₹462.85 (2026-10-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 5.8%, 3.5%, 1.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 69.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 11.6% from the peak ₹462.85 (2026-10-22) to the low ₹409.00 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 11.6% against the Nifty 500's 1.4% over the same weeks: 8.2x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.5 months, 2026-10-22 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹409.00 (2026-11-23) is -1.7% against the first ₹416.05 (2026-11-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹448.80 (2026-11-05) is 3.0% below the peak ₹462.85 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | a handle formed: its high ₹433.60 (2026-11-25) is the pivot | ✅ pass |
| Handle · core | A handle generally takes more than 1 or 2 weeks to form, and can take up to 6 weeks. | 9 sessions (1.8 weeks) from 2026-11-25 | ✅ pass |
| Handle · core | The handle has a downward shakeout. | low ₹413.30 on 2026-12-07, 0.2% under its first days' low | ❌ **fail** |
| Handle | Volume may dry up near the lows of the handle. | the quietest five sessions traded 42.3% of the 50-day average before the handle | ✅ pass |
| Handle · core | The handle forms in the upper half of the base (handles in the bottom half are weak). | handle low ₹413.30 against the base's midpoint ₹435.93 | ❌ **fail** |
| Handle · core | The handle forms above the 10-week moving average (below it is weak). | handle low ₹413.30 against the 10-week average ₹429.73 that day | ❌ **fail** |
| Handle · core | Upward wedging of the handle is error prone. | lows falling or flat, highs falling or flat | ✅ pass |
| Handle · core | The price drop in a handle should be contained within 10–12%, unless the base is very big. | 4.7% from the pivot ₹433.60 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-22 | Flat base forming for 32 sessions; pivot ₹462.85 is 10.8% above the last close ₹417.65 | no | clear uptrend, prior uptrend |
| Base on top of base | 2026-05-05 | Breakout on 2026-07-03 over the pivot ₹542.00 on volume +169.3% vs normal; last close ₹417.65, -22.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, market new lows |
| Double bottom | 2026-05-05 | Breakout on 2026-06-15 over the pivot ₹486.40 on volume +74.2% vs normal; last close ₹417.65, -14.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Saucer with handle | 2025-09-24 | Breakout on 2026-05-05 over the pivot ₹506.70 on volume +121.6% vs normal; last close ₹417.65, -17.6% from the pivot — since fallen below the base's last low | no | rounded, vs market, shakeout, upper half, no wedge |
| Double bottom | 2026-01-06 | Breakout on 2026-05-05 over the pivot ₹506.70 on volume +121.6% vs normal; last close ₹417.65, -17.6% from the pivot — since fallen below the base's last low | no | vs market, second bottom, shakeout, no wedge |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-05 over the pivot ₹506.70 on volume +121.6% vs normal; last close ₹417.65, -17.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows |
| Double bottom | 2026-03-09 | Breakout on 2026-04-16 over the pivot ₹482.45 on volume -18.2% vs normal; last close ₹417.65, -13.4% from the pivot | no | base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
