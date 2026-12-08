# 3MINDIA — 3M India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 203 sessions; pivot ₹37,300.00 is 34.4% above the last close ₹27,750.00.** Does not qualify — fails base length.

![weekly chart with the general market](../charts/3MINDIA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -20.3%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹27,750.00 | ₹38,030.00 | ₹26,410.00 | 27.0% | ₹28,705.50 | ₹32,087.33 | 6,935 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹38,030.00 | 2026-02-10 | ₹38,030.00 |
| 1st bottom | 2026-04-02 | ₹28,730.00 |
| middle of the W | 2026-08-14 | ₹37,300.00 |
| 2nd bottom -0.9% | 2026-10-23 | ₹28,485.00 |
| Pivot | 2026-08-14 | ₹37,300.00 |
| Last close | 2026-12-07 | ₹27,750.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 47.9% from ₹25,718.15 (2025-03-03) to ₹38,030.00 (2026-02-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.8%; the stock's usual weekly range 4.6%); ranges 11.4%, 3.3%, 3.6%, 2.3%, 3.2%, 0.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 25.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 2 such down week(s) (2026-11-08, 2026-11-13) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.1% from the peak ₹38,030.00 (2026-02-10) to the low ₹28,485.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.1% against the Nifty 500's 13.7% over the same weeks: 1.8x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 9.9 months, 2026-02-10 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹28,485.00 (2026-10-23) is -0.9% against the first ₹28,730.00 (2026-04-02) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹37,300.00 (2026-08-14) is 1.9% below the peak ₹38,030.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹37,300.00 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-04-27 | Breakout on 2026-07-03 over the pivot ₹34,545.00 on volume +181.2% vs normal; last close ₹27,750.00, -19.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Cup with handle | 2026-05-22 | Breakout on 2026-07-03 over the pivot ₹34,295.00 on volume +181.2% vs normal; last close ₹27,750.00, -19.1% from the pivot — since fallen below the base's last low | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk |
| Flat base | 2026-04-27 | Breakout on 2026-07-03 over the pivot ₹34,545.00 on volume +181.2% vs normal; last close ₹27,750.00, -19.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Double bottom | 2026-01-02 | Breakout on 2026-02-04 over the pivot ₹35,625.00 on volume +36.6% vs normal; last close ₹27,750.00, -22.1% from the pivot | no | base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
