# JNKINDIA — JNK INDIA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 100 sessions; pivot ₹478.25 is 39.6% above the last close ₹342.70.** Does not qualify — fails vs market, second bottom.

![weekly chart with the general market](../charts/JNKINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,116). It ranks 1,116 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +40.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹342.70 | ₹558.00 | ₹200.92 | 38.6% | ₹369.89 | ₹420.62 | 130,751 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹558.00 | 2026-07-15 | ₹558.00 |
| 1st bottom | 2026-08-13 | ₹380.35 |
| middle of the W | 2026-08-17 | ₹478.25 |
| 2nd bottom -5.3% | 2026-10-26 | ₹360.15 |
| Pivot | 2026-08-17 | ₹478.25 |
| Last close | 2026-12-07 | ₹342.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 177.7% from ₹200.92 (2026-01-28) to ₹558.00 (2026-07-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 11.0%); ranges 18.1%, 5.1%, 12.8%, 8.1%, 6.9%, 2.8% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 35.5% from the peak ₹558.00 (2026-07-15) to the low ₹360.15 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 35.5% against the Nifty 500's 10.0% over the same weeks: 3.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 4.8 months, 2026-07-15 to 2026-12-07 | ✅ pass |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹360.15 (2026-10-26) is -5.3% against the first ₹380.35 (2026-08-13) | ❌ **fail** |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹478.25 (2026-08-17) is 14.3% below the peak ₹558.00 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹478.25 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-29 | Right side of the W forming for 47 sessions; pivot ₹424.80 is 24.0% above the last close ₹342.70 | no | clear uptrend, vs market, base length |
| High tight flag | 2026-06-15 | Breakout on 2026-07-15 over the pivot ₹536.90 on volume -19.7% vs normal; last close ₹342.70, -36.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Double bottom | 2025-10-07 | Breakout on 2026-04-13 over the pivot ₹288.40 on volume +43.4% vs normal; last close ₹342.70, +18.8% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, middle, handle length, upper half, above 10wk, no wedge, handle drop |
| Double bottom | 2026-02-10 | Breakout on 2026-04-06 over the pivot ₹250.00 on volume +1.1% vs normal; last close ₹342.70, +37.1% from the pivot | no | clear uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
