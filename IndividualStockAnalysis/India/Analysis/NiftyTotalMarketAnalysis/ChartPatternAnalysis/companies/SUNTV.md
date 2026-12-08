# SUNTV — Sun TV Network Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 13 sessions; pivot ₹713.85 is 8.5% above the last close ₹658.20.** Does not qualify — fails on top, second length, market new lows.

![weekly chart with the general market](../charts/SUNTV.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +18.9%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹658.20 | ₹713.85 | ₹447.20 | 7.8% | ₹634.61 | ₹544.65 | 1,914,655 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-18 | ₹696.35 |
| top +4% | 2026-11-18 | ₹703.80 |
| 2nd base low | 2026-11-26 | ₹599.00 |
| Pivot | 2026-11-19 | ₹713.85 |
| Last close | 2026-12-07 | ₹658.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-20): the left peak is 4.4% under the year's high ₹691.40 (2025-04-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-20): up 37.6% from ₹480.20 (2026-01-23) to ₹660.70 (2026-04-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 9.8%, 16.0%, 4.0%, 3.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 114.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-11-18 over ₹673.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.4% over that pivot, to ₹703.80 on 2026-11-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹599.00 is 11.1% under the first base's pivot ₹673.95 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 13 sessions (2.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-04-20 | Breakout on 2026-11-18 over the pivot ₹673.95 on volume +58.7% vs normal; last close ₹658.20, -2.3% from the pivot | no | saucer shallow, vs market, no wedge, handle drop |
| Base on top of base | 2026-09-30 | Breakout on 2026-11-18 over the pivot ₹673.95 on volume +58.7% vs normal; last close ₹658.20, -2.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance |
| Flat base | 2026-06-16 | Breakout on 2026-09-29 over the pivot ₹533.00 on volume +478.7% vs normal; last close ₹658.20, +23.5% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways |
| Double bottom | 2026-06-16 | Breakout on 2026-09-24 over the pivot ₹511.80 on volume +537.2% vs normal; last close ₹658.20, +28.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, handle drop |
| Double bottom | 2026-07-30 | Breakout on 2026-09-22 over the pivot ₹485.50 on volume +647.2% vs normal; last close ₹658.20, +35.6% from the pivot | no | clear uptrend, prior uptrend, vs market, base length |
| Ascending base | 2026-01-01 | Breakout on 2026-04-16 over the pivot ₹629.90 on volume -51.6% vs normal; last close ₹658.20, +4.5% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume |
| Base on top of base | 2026-02-10 | Breakout on 2026-02-27 over the pivot ₹620.60 on volume +417.5% vs normal; last close ₹658.20, +6.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-01-01 | Breakout on 2026-02-09 over the pivot ₹565.00 on volume +64.6% vs normal; last close ₹658.20, +16.5% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
