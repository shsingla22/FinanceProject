# GAEL — Gujarat Ambuja Exports Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Breakout on 2026-07-30 over the pivot ₹168.15 on volume +329.1% vs normal; last close ₹137.51, -18.2% from the pivot.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/GAEL.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +21.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹137.51 | ₹184.99 | ₹110.85 | 25.7% | ₹148.69 | ₹157.38 | 740,887 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹177.92 | 2026-05-11 | ₹177.92 |
| 1st bottom | 2026-05-18 | ₹157.05 |
| middle of the W | 2026-05-21 | ₹168.15 |
| 2nd bottom -3.9% | 2026-06-02 | ₹151.00 |
| Pivot | 2026-05-21 | ₹168.15 |
| Breakout | 2026-07-30 | ₹172.59 |
| Last close | 2026-12-07 | ₹137.51 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 75.8% from ₹101.20 (2025-10-14) to ₹177.92 (2026-05-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 4.5%, 6.1%, 7.3%, 6.5%, 10.0%, 15.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 42.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-24, 2026-07-31); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 15.1% from the peak ₹177.92 (2026-05-11) to the low ₹151.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 15.1% against the Nifty 500's 2.3% over the same weeks: 6.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.6 months, 2026-05-11 to 2026-07-30 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹151.00 (2026-06-02) is -3.9% against the first ₹157.05 (2026-05-18) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹168.15 (2026-05-21) is 5.5% below the peak ₹177.92 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹168.15 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | +329.1% against the 50-day average on 2026-07-30 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹172.59, +2.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-13 | Breakout on 2026-05-07 over the pivot ₹161.00 on volume +179.8% vs normal; last close ₹137.51, -14.6% from the pivot — since fallen below the base's last low | no | second length, market new lows |
| Flat base | 2026-02-23 | Breakout on 2026-04-09 over the pivot ₹149.11 on volume +157.6% vs normal; last close ₹137.51, -7.8% from the pivot | no | flat depth |
| Cup with handle | 2026-02-23 | Breakout on 2026-04-01 over the pivot ₹138.00 on volume -14.4% vs normal; last close ₹137.51, -0.4% from the pivot | no | rounded, base length, upper half, above 10wk, breakout volume |
| Ascending base | 2026-01-05 | Breakout on 2026-02-20 over the pivot ₹143.80 on volume +83.8% vs normal; last close ₹137.51, -4.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three pullbacks, higher lows, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
