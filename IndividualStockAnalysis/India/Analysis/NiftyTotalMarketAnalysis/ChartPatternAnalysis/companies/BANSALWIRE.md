# BANSALWIRE — BANSAL WIRE INDUSTRIES L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 22 sessions; pivot ₹64.99 is 22.4% above the last close ₹53.09.** Does not qualify — fails on top, market new lows.

![weekly chart with the general market](../charts/BANSALWIRE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 832). It ranks 832 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -17.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹53.09 | ₹74.00 | ₹44.50 | 28.3% | ₹57.94 | ₹61.89 | 812,748 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹63.26 |
| top +7% | 2026-11-05 | ₹64.99 |
| 2nd base low | 2026-12-07 | ₹52.54 |
| Pivot | 2026-11-05 | ₹64.99 |
| Last close | 2026-12-07 | ₹53.09 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-06): the left peak is 9.4% under the year's high ₹74.00 (2026-07-03); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-06): up 50.7% from ₹44.50 (2026-03-30) to ₹67.04 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.8%; the stock's usual weekly range 8.1%); ranges 12.1%, 8.5%, 10.2%, 13.0%, 5.5%, 2.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹60.75 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.0% over that pivot, to ₹64.99 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹52.54 is 13.5% under the first base's pivot ₹60.75 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-06 | Breakout on 2026-11-05 over the pivot ₹60.75 on volume +124.2% vs normal; last close ₹53.09, -12.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Cup with handle | 2026-05-27 | Breakout on 2026-06-29 over the pivot ₹65.19 on volume +773.4% vs normal; last close ₹53.09, -18.6% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-29 over the pivot ₹66.31 on volume +773.4% vs normal; last close ₹53.09, -19.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2025-11-18 | Breakout on 2026-05-07 over the pivot ₹63.60 on volume +183.8% vs normal; last close ₹53.09, -16.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rounded, shakeout, no wedge |
| Base on top of base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹63.60 on volume +183.8% vs normal; last close ₹53.09, -16.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-02-16 | Breakout on 2026-04-08 over the pivot ₹53.09 on volume -14.3% vs normal; last close ₹53.09, +0.0% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
