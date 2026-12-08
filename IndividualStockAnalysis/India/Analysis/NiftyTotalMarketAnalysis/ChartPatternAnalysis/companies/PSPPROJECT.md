# PSPPROJECT — PSP PROJECTS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 34 sessions; pivot ₹819.00 is 7.2% above the last close ₹764.10.** Does not qualify — fails clear uptrend, flat depth.

![weekly chart with the general market](../charts/PSPPROJECT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 994). It ranks 994 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -14.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹764.10 | ₹1,143.00 | ₹569.20 | 33.1% | ₹761.88 | ₹863.58 | 73,411 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −16% | 2026-10-30 | ₹685.10 |
| base high ₹819.00 | 2026-11-05 | ₹819.00 |
| Pivot | 2026-11-05 | ₹819.00 |
| Last close | 2026-12-07 | ₹764.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.1% under the year's high ₹1,143.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 42.4% from ₹569.20 (2026-03-30) to ₹810.35 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 13.7%, 5.2%, 5.4%, 5.3%, 4.1%, 1.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 47.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.3% from the base's high ₹819.00 to its low ₹685.10 (2026-10-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +7.8% from the cup with handle pivot ₹751.90 (breakout 2026-04-28) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-03-25 | Breakout on 2026-06-04 over the pivot ₹883.75 on volume +619.2% vs normal; last close ₹764.10, -13.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-27 over the pivot ₹863.00 on volume +160.6% vs normal; last close ₹764.10, -11.5% from the pivot | no | clear uptrend, second length, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-04-28 over the pivot ₹751.90 on volume -2.1% vs normal; last close ₹764.10, +1.6% from the pivot | no | clear uptrend, rounded, base length, shakeout, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
