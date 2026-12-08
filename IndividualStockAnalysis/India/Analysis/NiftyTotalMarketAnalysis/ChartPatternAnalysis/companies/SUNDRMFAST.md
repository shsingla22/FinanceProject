# SUNDRMFAST — SUNDRAM FASTENERS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹1,109.50 is 8.3% above the last close ₹1,024.80.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/SUNDRMFAST.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 315). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +7.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,024.80 | ₹1,347.20 | ₹730.10 | 23.9% | ₹1,057.93 | ₹1,042.86 | 124,246 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,109.50 | 2026-11-05 | ₹1,109.50 |
| low −11% | 2026-11-26 | ₹992.40 |
| Pivot | 2026-11-05 | ₹1,109.50 |
| Last close | 2026-12-07 | ₹1,024.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.6% under the year's high ₹1,347.20 (2026-09-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 52.0% from ₹730.10 (2026-04-02) to ₹1,109.50 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 6.6%, 4.8%, 7.0%, 3.4%, 5.5%, 2.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 18.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.6% from the base's high ₹1,109.50 to its low ₹992.40 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +26.2% from the double bottom pivot ₹878.90 (breakout 2026-06-22) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-16 | Breakout on 2026-07-31 over the pivot ₹976.40 on volume -20.7% vs normal; last close ₹1,024.80, +5.0% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-05-04 | Breakout on 2026-06-25 over the pivot ₹916.80 on volume +152.3% vs normal; last close ₹1,024.80, +11.8% from the pivot | no | clear uptrend, prior uptrend |
| Double bottom | 2026-05-04 | Breakout on 2026-06-22 over the pivot ₹878.90 on volume -28.0% vs normal; last close ₹1,024.80, +16.6% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
