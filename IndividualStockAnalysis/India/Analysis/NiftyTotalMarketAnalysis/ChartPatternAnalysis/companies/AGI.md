# AGI — AGI GREENPAC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹722.00 is 14.4% above the last close ₹631.30.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/AGI.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 817). It ranks 817 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -18.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹631.30 | ₹851.00 | ₹465.00 | 25.8% | ₹679.92 | ₹697.08 | 90,464 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹722.00 | 2026-11-12 | ₹722.00 |
| low −13% | 2026-12-04 | ₹627.40 |
| Pivot | 2026-11-12 | ₹722.00 |
| Last close | 2026-12-07 | ₹631.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.2% under the year's high ₹851.00 (2026-09-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.3% from ₹465.00 (2026-03-23) to ₹722.00 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 7.7%, 8.0%, 5.4%, 6.9%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 16.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.1% from the base's high ₹722.00 to its low ₹627.40 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +3.4% from the cup with handle pivot ₹698.00 (breakout 2026-06-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-28 | Breakout on 2026-09-21 over the pivot ₹806.80 on volume +545.1% vs normal; last close ₹631.30, -21.8% from the pivot — since fallen below the base's last low | no | clear uptrend, second length |
| Cup with handle | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹743.95 on volume +357.6% vs normal; last close ₹631.30, -15.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-06-19 | Breakout on 2026-08-21 over the pivot ₹743.95 on volume +357.6% vs normal; last close ₹631.30, -15.1% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, no wedge |
| Base on top of base | 2026-06-17 | Breakout on 2026-08-21 over the pivot ₹748.00 on volume +357.6% vs normal; last close ₹631.30, -15.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-01-02 | Breakout on 2026-06-16 over the pivot ₹698.00 on volume +29.2% vs normal; last close ₹631.30, -9.6% from the pivot | no | clear uptrend, prior uptrend, vs market, handle length, upper half, handle drop, breakout volume |
| Flat base | 2026-04-29 | Breakout on 2026-06-16 over the pivot ₹698.00 on volume +29.2% vs normal; last close ₹631.30, -9.6% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
