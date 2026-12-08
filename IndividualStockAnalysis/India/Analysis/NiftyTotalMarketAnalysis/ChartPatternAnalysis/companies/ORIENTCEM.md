# ORIENTCEM — Orient Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹132.00 is 11.6% above the last close ₹118.32.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/ORIENTCEM.png)

**The market around it.** It ranks 1,091 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -29.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹118.32 | ₹179.00 | ₹109.29 | 33.9% | ₹119.77 | ₹128.38 | 324,033 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹129.23 |
| top +2% | 2026-11-19 | ₹131.47 |
| 2nd base low | 2026-12-07 | ₹117.30 |
| Pivot | 2026-11-23 | ₹132.00 |
| Last close | 2026-12-07 | ₹118.32 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is 46.2% under the year's high ₹267.80 (2025-07-28) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 17.7% from ₹122.32 (2026-03-30) to ₹143.99 (2026-07-06) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 7.0%, 5.7%, 7.9%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 12.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹128.34 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.4% over that pivot, to ₹131.47 on 2026-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹117.30 is 8.6% under the first base's pivot ₹128.34 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-06 | Breakout on 2026-11-19 over the pivot ₹128.34 on volume -2.0% vs normal; last close ₹118.32, -7.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, rounded, upper half, breakout volume |
| Double bottom | 2026-04-29 | Breakout on 2026-07-03 over the pivot ₹139.09 on volume +209.8% vs normal; last close ₹118.32, -14.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
