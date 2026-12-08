# IREDA — Indian Renewable Energy Development Agency Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 228 sessions; pivot ₹142.85 is 16.8% above the last close ₹122.27.** Does not qualify — fails clear uptrend, prior uptrend, base length.

![weekly chart with the general market](../charts/IREDA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -14.2%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹122.27 | ₹149.48 | ₹98.78 | 18.2% | ₹114.67 | ₹118.59 | 11,371,007 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹149.48 | 2026-01-05 | ₹149.48 |
| 1st bottom | 2026-03-30 | ₹108.65 |
| middle of the W | 2026-04-22 | ₹142.85 |
| 2nd bottom -1.2% | 2026-09-16 | ₹107.40 |
| Pivot | 2026-04-22 | ₹142.85 |
| Last close | 2026-12-07 | ₹122.27 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.2% under the year's high ₹234.29 (2025-01-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 15.8% from ₹129.11 (2025-12-09) to ₹149.48 (2026-01-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 11.9%, 11.5%, 14.5%, 7.4%, 7.4%, 1.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 40.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 1 such down week(s) (2026-10-01) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 28.2% from the peak ₹149.48 (2026-01-05) to the low ₹107.40 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 28.2% against the Nifty 500's 14.7% over the same weeks: 1.9x | ✅ pass |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 11.0 months, 2026-01-05 to 2026-12-07 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹107.40 (2026-09-16) is -1.2% against the first ₹108.65 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹142.85 (2026-04-22) is 4.4% below the peak ₹149.48 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹142.85 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Second base forming for 12 sessions; pivot ₹133.60 is 9.3% above the last close ₹122.27 | no | clear uptrend, prior uptrend, short advance, second length, market new lows |
| Cup with handle | 2026-06-22 | Breakout on 2026-11-19 over the pivot ₹123.99 on volume +1603.6% vs normal; last close ₹122.27, -1.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half |
| Flat base | 2026-08-25 | Breakout on 2026-11-19 over the pivot ₹123.99 on volume +1603.6% vs normal; last close ₹122.27, -1.4% from the pivot | no | clear uptrend, prior uptrend, flat depth |
| Double bottom | 2026-09-28 | Breakout on 2026-11-05 over the pivot ₹110.10 on volume +48.5% vs normal; last close ₹122.27, +11.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
