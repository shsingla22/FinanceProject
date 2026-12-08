# CYIENTDLM — CYIENT DLM LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹894.30 is 2.2% above the last close ₹875.35.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/CYIENTDLM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 686). Its size segment is the Nifty Microcap 250. Over the last year: the stock +103.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹875.35 | ₹1,061.00 | ₹265.20 | 17.5% | ₹830.63 | ₹713.70 | 559,724 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹894.30 | 2026-11-16 | ₹894.30 |
| low −17% | 2026-11-25 | ₹740.00 |
| Pivot | 2026-11-16 | ₹894.30 |
| Last close | 2026-12-07 | ₹875.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.7% under the year's high ₹1,061.00 (2026-10-14) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 237.2% from ₹265.20 (2026-03-30) to ₹894.30 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 6.0%; the stock's usual weekly range 10.0%); ranges 10.4%, 11.1%, 11.9%, 6.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 94.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.3% from the base's high ₹894.30 to its low ₹740.00 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -7.7% from the cup with handle pivot ₹968.70 (breakout 2026-10-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-09-08 | Breakout on 2026-10-14 over the pivot ₹1,020.00 on volume +17.8% vs normal; last close ₹875.35, -14.2% from the pivot (the same base also meets the flat base rules) | no | pole gain, pole weeks, breakout volume |
| Cup with handle | 2026-09-08 | Breakout on 2026-10-07 over the pivot ₹968.70 on volume +106.5% vs normal; last close ₹875.35, -9.6% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half |
| Flat base | 2026-07-22 | Breakout on 2026-08-17 over the pivot ₹737.00 on volume -26.8% vs normal; last close ₹875.35, +18.8% from the pivot | no | flat length, flat depth, breakout volume |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-03 over the pivot ₹499.30 on volume +540.2% vs normal; last close ₹875.35, +75.3% from the pivot | no | clear uptrend, market new lows |
| Flat base | 2026-05-08 | Breakout on 2026-06-02 over the pivot ₹445.95 on volume -54.3% vs normal; last close ₹875.35, +96.3% from the pivot | no | clear uptrend, flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
