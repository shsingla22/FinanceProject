# KRN — KRN HEAT EXCHANGER AND REFRIGERATION Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 41 sessions; pivot ₹1,237.00 is 19.9% above the last close ₹1,031.90.** Does not qualify — fails vs market, base length, second bottom, middle.

![weekly chart with the general market](../charts/KRN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +26.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,031.90 | ₹1,687.00 | ₹589.80 | 38.8% | ₹1,074.53 | ₹1,238.46 | 489,162 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,519.00 | 2026-10-08 | ₹1,519.00 |
| 1st bottom | 2026-10-26 | ₹980.20 |
| middle of the W | 2026-10-29 | ₹1,237.00 |
| 2nd bottom -5.9% | 2026-11-08 | ₹922.70 |
| Pivot | 2026-10-29 | ₹1,237.00 |
| Last close | 2026-12-07 | ₹1,031.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 10.0% under the year's high ₹1,687.00 (2026-09-09); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 157.5% from ₹589.80 (2026-01-27) to ₹1,519.00 (2026-10-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 17.1%, 12.2%, 8.7%, 6.7%, 12.6%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-08) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 39.3% from the peak ₹1,519.00 (2026-10-08) to the low ₹922.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 39.3% against the Nifty 500's 3.8% over the same weeks: 10.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.0 months, 2026-10-08 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹922.70 (2026-11-08) is -5.9% against the first ₹980.20 (2026-10-26) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,237.00 (2026-10-29) is 18.6% below the peak ₹1,519.00 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,237.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-16 | Breakout on 2026-08-12 over the pivot ₹1,319.00 on volume +188.8% vs normal; last close ₹1,031.90, -21.8% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, second length, market new lows |
| Cup with handle | 2026-06-15 | Breakout on 2026-07-16 over the pivot ₹1,287.90 on volume -45.1% vs normal; last close ₹1,031.90, -19.9% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2026-06-15 | Breakout on 2026-07-16 over the pivot ₹1,287.90 on volume -45.1% vs normal; last close ₹1,031.90, -19.9% from the pivot | no | depth, vs market, base length, breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹934.90 on volume -60.0% vs normal; last close ₹1,031.90, +10.4% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
