# ATUL — Atul Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-08-10 over the pivot ₹6,829.00 on volume +1.4% vs normal; last close ₹5,020.50, -26.5% from the pivot.** Does not qualify — fails prior uptrend, depth, breakout volume.

![weekly chart with the general market](../charts/ATUL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,020.50 | ₹7,180.00 | ₹4,960.00 | 30.1% | ₹5,338.70 | ₹6,097.20 | 48,229 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹7,180.00 | 2026-05-07 | ₹7,180.00 |
| 1st bottom | 2026-06-02 | ₹6,539.00 |
| middle of the W | 2026-06-05 | ₹6,829.00 |
| 2nd bottom -2.1% | 2026-06-19 | ₹6,401.50 |
| Pivot | 2026-06-05 | ₹6,829.00 |
| Breakout | 2026-08-10 | ₹6,854.00 |
| Last close | 2026-12-07 | ₹5,020.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.8% under the year's high ₹7,788.00 (2025-07-07); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 29.1% from ₹5,560.50 (2026-01-21) to ₹7,180.00 (2026-05-07) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 7.4%, 6.8%, 6.1%, 7.1%, 5.2%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 23.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31); 1 such down week(s) (2026-07-17) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 10.8% from the peak ₹7,180.00 (2026-05-07) to the low ₹6,401.50 | ❌ **fail** |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 10.8% against the Nifty 500's 4.7% over the same weeks: 2.3x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 3.1 months, 2026-05-07 to 2026-08-10 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹6,401.50 (2026-06-19) is -2.1% against the first ₹6,539.00 (2026-06-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹6,829.00 (2026-06-05) is 4.9% below the peak ₹7,180.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹6,829.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +1.4% against the 50-day average on 2026-08-10 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹6,854.00, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-12-19 | Breakout on 2026-05-06 over the pivot ₹7,054.00 on volume -5.1% vs normal; last close ₹5,020.50, -28.8% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and base on top of base rules) | no | clear uptrend, breakout volume |
| Cup with handle | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹6,538.00 on volume -14.1% vs normal; last close ₹5,020.50, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-03 | Breakout on 2026-04-15 over the pivot ₹6,538.00 on volume -14.1% vs normal; last close ₹5,020.50, -23.2% from the pivot — since fallen below the base's last low | no | clear uptrend, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-02-27 | Breakout on 2026-04-15 over the pivot ₹6,538.00 on volume -14.1% vs normal; last close ₹5,020.50, -23.2% from the pivot | no | clear uptrend, depth, base length, breakout volume |
| Double bottom | 2025-09-18 | Breakout on 2026-02-03 over the pivot ₹6,254.00 on volume +313.6% vs normal; last close ₹5,020.50, -19.7% from the pivot | no | clear uptrend, vs market |
| Double bottom | 2025-11-18 | Breakout on 2025-12-23 over the pivot ₹6,011.00 on volume +60.3% vs normal; last close ₹5,020.50, -16.5% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom |
| Cup with handle | 2025-11-18 | Breakout on 2025-12-19 over the pivot ₹5,945.00 on volume +253.7% vs normal; last close ₹5,020.50, -15.6% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, rounded, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
