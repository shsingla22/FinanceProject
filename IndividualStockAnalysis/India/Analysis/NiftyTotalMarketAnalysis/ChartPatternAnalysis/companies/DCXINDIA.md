# DCXINDIA — DCX SYSTEMS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹168.50 is 7.5% above the last close ₹156.76.** Does not qualify — fails clear uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/DCXINDIA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,214). It ranks 1,214 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -13.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹156.76 | ₹225.96 | ₹128.96 | 30.6% | ₹147.38 | ₹170.88 | 1,882,672 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹168.50 | 2026-11-12 | ₹168.50 |
| low −17% | 2026-11-26 | ₹139.10 |
| Pivot | 2026-11-12 | ₹168.50 |
| Last close | 2026-12-07 | ₹156.76 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 25.4% under the year's high ₹225.96 (2026-05-08) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.7% from ₹128.96 (2026-10-26) to ₹168.50 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 18.1%, 10.8%, 7.4%, 10.3%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 17.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.4% from the base's high ₹168.50 to its low ₹139.10 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -19.2% from the double bottom pivot ₹208.49 (breakout 2026-05-07) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-23 | Breakout on 2026-05-07 over the pivot ₹208.49 on volume -3.9% vs normal; last close ₹156.76, -24.8% from the pivot | no | clear uptrend, breakout volume |
| Flat base | 2026-02-18 | Breakout on 2026-05-07 over the pivot ₹212.82 on volume -3.9% vs normal; last close ₹156.76, -26.3% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
