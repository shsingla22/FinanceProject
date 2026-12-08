# FLAIR — FLAIR WRITING INDUST LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 87 sessions; pivot ₹263.80 is 9.5% above the last close ₹240.90.** Does not qualify — fails clear uptrend, prior uptrend, flat depth.

![weekly chart with the general market](../charts/FLAIR.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,093). It ranks 1,093 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -19.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹240.90 | ₹345.00 | ₹216.82 | 30.2% | ₹237.91 | ₹251.29 | 169,884 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹263.80 | 2026-08-03 | ₹263.80 |
| low −18% | 2026-10-01 | ₹216.82 |
| Pivot | 2026-08-03 | ₹263.80 |
| Last close | 2026-12-07 | ₹240.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 26.1% under the year's high ₹357.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 8.6% from ₹242.90 (2026-07-24) to ₹263.80 (2026-08-03) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 13.4%, 2.3%, 6.8%, 9.9%, 6.7%, 2.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 34.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-27); 1 such down week(s) (2026-11-20) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 87 sessions (17.4 weeks) from 2026-08-03 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.8% from the base's high ₹263.80 to its low ₹216.82 (2026-10-01) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -12.9% from the cup with handle pivot ₹302.95 (breakout 2026-04-08) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-10-16 | Ascending base forming for 35 sessions; pivot ₹259.98 is 7.9% above the last close ₹240.90 | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Double bottom | 2025-11-07 | Breakout on 2026-04-17 over the pivot ₹329.60 on volume +149.4% vs normal; last close ₹240.90, -26.9% from the pivot — since fallen below the base's last low | no | vs market, second bottom, handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-02-12 | Breakout on 2026-04-17 over the pivot ₹329.60 on volume +149.4% vs normal; last close ₹240.90, -26.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top |
| Double bottom | 2026-02-12 | Breakout on 2026-04-16 over the pivot ₹325.60 on volume +14.9% vs normal; last close ₹240.90, -26.0% from the pivot — since fallen below the base's last low | no | vs market, base length, second bottom, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Cup with handle | 2026-03-18 | Breakout on 2026-04-08 over the pivot ₹302.95 on volume -50.6% vs normal; last close ₹240.90, -20.5% from the pivot — since fallen below the base's last low | no | rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-01-14 | Breakout on 2026-02-12 over the pivot ₹313.90 on volume +403.1% vs normal; last close ₹240.90, -23.3% from the pivot | no | depth, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
