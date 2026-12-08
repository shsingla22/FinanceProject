# SIMPLEXINF — SIMPLEX INFRASTRUCTURES L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹308.60 is 5.1% above the last close ₹293.75 (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows.

![weekly chart with the general market](../charts/SIMPLEXINF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,182). It ranks 1,182 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +5.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹293.75 | ₹308.60 | ₹137.00 | 4.8% | ₹279.17 | ₹261.69 | 265,405 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹302.20 |
| top +4% | 2026-11-12 | ₹305.10 |
| 2nd base low | 2026-11-18 | ₹280.50 |
| Pivot | 2026-11-13 | ₹308.60 |
| Last close | 2026-12-07 | ₹293.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-19): the left peak is 7.3% under the year's high ₹318.00 (2025-11-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-19): up 115.1% from ₹137.00 (2026-03-30) to ₹294.65 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 6.9%; the stock's usual weekly range 11.4%); ranges 12.1%, 8.5%, 5.0%, 6.4%, 4.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 79.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-12 over ₹294.65 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.5% over that pivot, to ₹305.10 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹280.50 is 4.8% under the first base's pivot ₹294.65 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Breakout on 2026-11-12 over the pivot ₹294.65 on volume +434.8% vs normal; last close ₹293.75, -0.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Flat base | 2026-08-31 | Breakout on 2026-10-19 over the pivot ₹282.59 on volume +529.8% vs normal; last close ₹293.75, +3.9% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-08-31 | Breakout on 2026-10-14 over the pivot ₹263.00 on volume +656.7% vs normal; last close ₹293.75, +11.7% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
