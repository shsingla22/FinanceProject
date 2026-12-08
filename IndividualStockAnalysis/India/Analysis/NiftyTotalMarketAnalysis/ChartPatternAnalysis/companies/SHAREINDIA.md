# SHAREINDIA — Share India Securities Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹195.00 is 12.9% above the last close ₹172.65.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/SHAREINDIA.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +3.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹172.65 | ₹233.35 | ₹115.36 | 26.0% | ₹179.53 | ₹172.77 | 1,355,192 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹195.00 | 2026-11-03 | ₹195.00 |
| low −12% | 2026-12-04 | ₹171.20 |
| Pivot | 2026-11-03 | ₹195.00 |
| Last close | 2026-12-07 | ₹172.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 16.4% under the year's high ₹233.35 (2026-09-18) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 69.0% from ₹115.36 (2026-03-30) to ₹195.00 (2026-11-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 17.9%, 7.9%, 7.0%, 6.3%, 6.6%, 1.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-03 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.2% from the base's high ₹195.00 to its low ₹171.20 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +37.5% from the cup with handle pivot ₹141.79 (breakout 2026-07-07) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-08 | Breakout on 2026-09-17 over the pivot ₹212.33 on volume +483.7% vs normal; last close ₹172.65, -18.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance |
| Double bottom | 2026-07-27 | Breakout on 2026-09-09 over the pivot ₹178.85 on volume +634.7% vs normal; last close ₹172.65, -3.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, upper half, above 10wk |
| Cup with handle | 2026-02-10 | Breakout on 2026-07-07 over the pivot ₹154.95 on volume +11552.1% vs normal; last close ₹172.65, +11.4% from the pivot | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, handle drop |
| Cup with handle | 2026-05-20 | Breakout on 2026-07-07 over the pivot ₹141.79 on volume +11552.1% vs normal; last close ₹172.65, +21.8% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2026-04-22 | Breakout on 2026-07-07 over the pivot ₹154.95 on volume +11552.1% vs normal; last close ₹172.65, +11.4% from the pivot | no | clear uptrend, depth, vs market, base length, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-04-15 | Breakout on 2026-07-07 over the pivot ₹154.95 on volume +11552.1% vs normal; last close ₹172.65, +11.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows |
| Double bottom | 2026-02-10 | Breakout on 2026-04-09 over the pivot ₹139.92 on volume -16.9% vs normal; last close ₹172.65, +23.4% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
