# SOLARINDS — Solar Industries India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 57 sessions; pivot ₹20,880.00 is 5.1% above the last close ₹19,865.00.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/SOLARINDS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +49.9%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹19,865.00 | ₹22,700.00 | ₹11,646.00 | 12.5% | ₹19,319.80 | ₹19,103.23 | 150,110 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹22,700.00 | 2026-09-15 | ₹22,700.00 |
| 1st bottom | 2026-10-23 | ₹18,127.00 |
| middle of the W | 2026-11-03 | ₹20,880.00 |
| 2nd bottom -2.3% | 2026-11-06 | ₹17,711.00 |
| Pivot | 2026-11-03 | ₹20,880.00 |
| Last close | 2026-12-07 | ₹19,865.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.9% from ₹11,646.00 (2025-12-18) to ₹22,700.00 (2026-09-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 17.0%, 5.6%, 4.7%, 7.6%, 6.3%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 47.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 22.0% from the peak ₹22,700.00 (2026-09-15) to the low ₹17,711.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 22.0% against the Nifty 500's 6.6% over the same weeks: 3.3x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.7 months, 2026-09-15 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹17,711.00 (2026-11-06) is -2.3% against the first ₹18,127.00 (2026-10-23) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹20,880.00 (2026-11-03) is 8.0% below the peak ₹22,700.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹20,880.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-03 | Flat base forming for 24 sessions; pivot ₹20,880.00 is 5.1% above the last close ₹19,865.00 | no | flat length, flat depth |
| Double bottom | 2026-11-03 | Breakout on 2026-11-30 over the pivot ₹19,520.00 on volume +50.2% vs normal; last close ₹19,865.00, +1.8% from the pivot | no | vs market, base length, second bottom |
| Base on top of base | 2026-08-13 | Breakout on 2026-08-27 over the pivot ₹20,422.00 on volume +33.8% vs normal; last close ₹19,865.00, -2.7% from the pivot | no | second length, market new lows, breakout volume |
| Base on top of base | 2026-07-20 | Breakout on 2026-08-13 over the pivot ₹19,187.00 on volume +464.4% vs normal; last close ₹19,865.00, +3.5% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Cup with handle | 2026-05-29 | Breakout on 2026-07-20 over the pivot ₹18,972.00 on volume +32.6% vs normal; last close ₹19,865.00, +4.7% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-05-29 | Breakout on 2026-07-20 over the pivot ₹18,972.00 on volume +32.6% vs normal; last close ₹19,865.00, +4.7% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-05-19 | Breakout on 2026-07-20 over the pivot ₹18,972.00 on volume +32.6% vs normal; last close ₹19,865.00, +4.7% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Cup with handle | 2026-03-06 | Breakout on 2026-05-08 over the pivot ₹15,995.00 on volume -26.5% vs normal; last close ₹19,865.00, +24.2% from the pivot | no | clear uptrend, vs market, base length, shakeout, no wedge, breakout volume |
| Saucer with handle | 2025-06-30 | Breakout on 2026-05-08 over the pivot ₹15,995.00 on volume -26.5% vs normal; last close ₹19,865.00, +24.2% from the pivot | no | saucer shallow, vs market, shakeout, no wedge, breakout volume |
| Base on top of base | 2026-01-28 | Breakout on 2026-03-04 over the pivot ₹14,130.00 on volume +309.9% vs normal; last close ₹19,865.00, +40.6% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows |
| Cup with handle | 2025-11-12 | Breakout on 2026-01-28 over the pivot ₹13,739.00 on volume +130.4% vs normal; last close ₹19,865.00, +44.6% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
