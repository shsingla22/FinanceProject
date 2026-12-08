# PNGSREVA — PNGS REVA DIAMOND JEWEL L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-10-07 over the pivot ₹564.50 on volume +843.9% vs normal; last close ₹525.00, -7.0% from the pivot.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/PNGSREVA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,249). It ranks 1,249 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +27.5%, Nifty 500 +8.2%, Nifty Microcap 250 +24.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹525.00 | ₹738.00 | ₹324.25 | 28.9% | ₹599.21 | ₹504.53 | 870,078 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹644.00 | 2026-08-12 | ₹644.00 |
| 1st bottom | 2026-09-01 | ₹492.55 |
| middle of the W | 2026-09-07 | ₹564.50 |
| 2nd bottom -2.2% | 2026-09-16 | ₹481.70 |
| Pivot | 2026-09-07 | ₹564.50 |
| Breakout | 2026-10-07 | ₹631.00 |
| Last close | 2026-12-07 | ₹525.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 98.6% from ₹324.25 (2026-03-30) to ₹644.00 (2026-08-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 7.7%; the stock's usual weekly range 12.8%); ranges 7.3%, 10.1%, 8.1%, 33.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 11.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-09); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.2% from the peak ₹644.00 (2026-08-12) to the low ₹481.70 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.2% against the Nifty 500's 5.0% over the same weeks: 5.0x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 1.8 months, 2026-08-12 to 2026-10-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹481.70 (2026-09-16) is -2.2% against the first ₹492.55 (2026-09-01) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹564.50 (2026-09-07) is 12.3% below the peak ₹644.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹564.50 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +843.9% against the 50-day average on 2026-10-07 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹631.00, +11.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-07-29 | Breakout on 2026-10-07 over the pivot ₹574.05 on volume +843.9% vs normal; last close ₹525.00, -8.5% from the pivot | no | higher lows, market pullbacks |
| Base on top of base | 2026-07-02 | Breakout on 2026-07-29 over the pivot ₹434.00 on volume +2785.1% vs normal; last close ₹525.00, +21.0% from the pivot (the same base also meets the ascending base rules) | no | second length, market new lows |
| Double bottom | 2026-04-29 | Breakout on 2026-07-02 over the pivot ₹408.30 on volume -33.7% vs normal; last close ₹525.00, +28.6% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
