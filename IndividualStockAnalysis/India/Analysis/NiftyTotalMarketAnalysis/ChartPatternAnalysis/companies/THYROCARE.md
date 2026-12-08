# THYROCARE — Thyrocare Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 11 sessions; pivot ₹558.15 is 6.2% above the last close ₹525.35.** Does not qualify — fails clear uptrend, second length, market new lows.

![weekly chart with the general market](../charts/THYROCARE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +8.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹525.35 | ₹662.00 | ₹342.55 | 20.6% | ₹500.11 | ₹532.41 | 782,825 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹528.45 |
| top +7% | 2026-11-20 | ₹554.70 |
| 2nd base low | 2026-12-02 | ₹508.10 |
| Pivot | 2026-11-23 | ₹558.15 |
| Last close | 2026-12-07 | ₹525.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-29): the left peak is 21.3% under the year's high ₹662.00 (2026-08-12) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-29): up 52.0% from ₹342.55 (2026-03-23) to ₹520.80 (2026-10-29) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 10.6%, 8.7%, 5.4%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 3.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-20 over ₹520.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.5% over that pivot, to ₹554.70 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹508.10 is 2.4% under the first base's pivot ₹520.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 11 sessions (2.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-29 | Breakout on 2026-11-20 over the pivot ₹520.80 on volume +1702.6% vs normal; last close ₹525.35, +0.9% from the pivot | no | clear uptrend, flat length |
| Base on top of base | 2026-06-08 | Breakout on 2026-08-10 over the pivot ₹617.45 on volume -55.9% vs normal; last close ₹525.35, -14.9% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-06-09 | Breakout on 2026-07-27 over the pivot ₹574.90 on volume +506.2% vs normal; last close ₹525.35, -8.6% from the pivot | no | depth, vs market, base length |
| Cup with handle | 2026-06-09 | Breakout on 2026-06-23 over the pivot ₹553.70 on volume +51.9% vs normal; last close ₹525.35, -5.1% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, shakeout, upper half |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-08 over the pivot ₹530.00 on volume +151.6% vs normal; last close ₹525.35, -0.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Flat base | 2026-02-18 | Breakout on 2026-05-06 over the pivot ₹439.00 on volume +178.7% vs normal; last close ₹525.35, +19.7% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
