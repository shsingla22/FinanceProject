# LOTUSDEV — SRI LOTUS DEVELOPERS AND REALTY Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 25 sessions; pivot ₹241.50 is 4.9% above the last close ₹230.26.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/LOTUSDEV.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +38.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹230.26 | ₹252.40 | ₹102.20 | 8.8% | ₹233.94 | ₹192.35 | 1,544,330 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹252.40 | 2026-11-02 | ₹252.40 |
| 1st bottom | 2026-11-09 | ₹221.51 |
| middle of the W | 2026-11-18 | ₹241.50 |
| 2nd bottom -4.0% | 2026-12-01 | ₹212.70 |
| Pivot | 2026-11-18 | ₹241.50 |
| Last close | 2026-12-07 | ₹230.26 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 147.0% from ₹102.20 (2026-03-30) to ₹252.40 (2026-11-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 2 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 10.3%, 2.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 47.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.7% from the peak ₹252.40 (2026-11-02) to the low ₹212.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.7% against the Nifty 500's 1.4% over the same weeks: 11.1x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.1 months, 2026-11-02 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹212.70 (2026-12-01) is -4.0% against the first ₹221.51 (2026-11-09) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹241.50 (2026-11-18) is 4.3% below the peak ₹252.40 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹241.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-02 | Flat base forming for 25 sessions; pivot ₹252.40 is 9.6% above the last close ₹230.26 | no | flat depth |
| Cup with handle | 2026-08-03 | Breakout on 2026-09-04 over the pivot ₹190.25 on volume -44.2% vs normal; last close ₹230.26, +21.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, breakout volume |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-22 over the pivot ₹154.40 on volume +2491.4% vs normal; last close ₹230.26, +49.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Flat base | 2026-05-11 | Breakout on 2026-06-25 over the pivot ₹149.83 on volume +297.4% vs normal; last close ₹230.26, +53.7% from the pivot | no | clear uptrend |
| Cup with handle | 2026-05-11 | Breakout on 2026-06-22 over the pivot ₹144.75 on volume +62.1% vs normal; last close ₹230.26, +59.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, above 10wk |
| Double bottom | 2026-05-11 | Breakout on 2026-06-22 over the pivot ₹143.00 on volume +62.1% vs normal; last close ₹230.26, +61.0% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
