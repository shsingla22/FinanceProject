# ADVENZYMES — Advanced Enzyme Tech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹299.70 is 2.8% above the last close ₹291.50.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows.

![weekly chart with the general market](../charts/ADVENZYMES.png)

**The market around it.** It ranks 986 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -6.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹291.50 | ₹419.00 | ₹246.80 | 30.4% | ₹276.88 | ₹307.82 | 220,711 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹296.25 |
| top +4% | 2026-11-19 | ₹299.70 |
| 2nd base low | 2026-12-07 | ₹271.00 |
| Pivot | 2026-11-19 | ₹299.70 |
| Last close | 2026-12-07 | ₹291.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-10): the left peak is 25.8% under the year's high ₹419.00 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-10): up 23.4% from ₹251.95 (2026-03-30) to ₹311.00 (2026-09-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 8.2%, 6.4%, 4.1%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 42.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹288.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.1% over that pivot, to ₹299.70 on 2026-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹271.00 is 5.9% under the first base's pivot ₹288.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-10 | Breakout on 2026-11-19 over the pivot ₹288.00 on volume +190.3% vs normal; last close ₹291.50, +1.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk |
| Double bottom | 2025-11-13 | Breakout on 2026-04-27 over the pivot ₹312.90 on volume +792.2% vs normal; last close ₹291.50, -6.8% from the pivot — since fallen below the base's last low | no | clear uptrend, upper half |
| Double bottom | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹303.85 on volume +460.6% vs normal; last close ₹291.50, -4.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
