# BHAGERIA — BHAGERIA INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 45 sessions; pivot ₹407.80 is 17.3% above the last close ₹347.75.** Does not qualify — fails vs market, base length.

![weekly chart with the general market](../charts/BHAGERIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,239). It ranks 1,239 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +98.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹347.75 | ₹415.80 | ₹127.51 | 16.4% | ₹357.47 | ₹280.53 | 226,321 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹415.80 | 2026-10-01 | ₹415.80 |
| 1st bottom | 2026-10-21 | ₹316.20 |
| middle of the W | 2026-10-30 | ₹407.80 |
| 2nd bottom -2.2% | 2026-11-25 | ₹309.20 |
| Pivot | 2026-10-30 | ₹407.80 |
| Last close | 2026-12-07 | ₹347.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 226.1% from ₹127.51 (2026-03-30) to ₹415.80 (2026-10-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 12.5%, 7.9%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 25.6% from the peak ₹415.80 (2026-10-01) to the low ₹309.20 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 25.6% against the Nifty 500's 3.8% over the same weeks: 6.8x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 2.2 months, 2026-10-01 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹309.20 (2026-11-25) is -2.2% against the first ₹316.20 (2026-10-21) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹407.80 (2026-10-30) is 1.9% below the peak ₹415.80 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹407.80 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-10-01 | Flag forming for 45 sessions; pivot ₹415.80 is 19.6% above the last close ₹347.75 | no | flag depth, flag volume |
| Double bottom | 2026-06-23 | Breakout on 2026-08-28 over the pivot ₹236.90 on volume +219.4% vs normal; last close ₹347.75, +46.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-28 over the pivot ₹236.90 on volume +219.4% vs normal; last close ₹347.75, +46.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Double bottom | 2026-07-24 | Breakout on 2026-08-27 over the pivot ₹224.00 on volume +249.0% vs normal; last close ₹347.75, +55.2% from the pivot | no | vs market, base length |
| Flat base | 2026-04-24 | Breakout on 2026-06-05 over the pivot ₹187.46 on volume +3898.2% vs normal; last close ₹347.75, +85.5% from the pivot | no | clear uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
