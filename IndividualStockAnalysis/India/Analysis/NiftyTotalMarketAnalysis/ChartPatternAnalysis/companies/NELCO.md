# NELCO — NELCO LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹844.15 is 16.9% above the last close ₹721.85.** Does not qualify — fails clear uptrend, flat length, sideways.

![weekly chart with the general market](../charts/NELCO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,140). It ranks 1,140 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -14.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹721.85 | ₹1,120.00 | ₹500.10 | 35.5% | ₹755.28 | ₹845.04 | 141,102 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹844.15 | 2026-11-11 | ₹844.15 |
| low −15% | 2026-12-07 | ₹720.00 |
| Pivot | 2026-11-11 | ₹844.15 |
| Last close | 2026-12-07 | ₹721.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.6% under the year's high ₹1,120.00 (2026-08-17) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.8% from ₹500.10 (2026-03-30) to ₹844.15 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 12.4%, 6.5%, 6.4%, 4.4%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.7% from the base's high ₹844.15 to its low ₹720.00 (2026-12-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +13.3% from the double bottom pivot ₹745.00 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-19 | Breakout on 2026-07-31 over the pivot ₹993.80 on volume +301.9% vs normal; last close ₹721.85, -27.4% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Double bottom | 2026-06-19 | Breakout on 2026-07-28 over the pivot ₹958.05 on volume -23.9% vs normal; last close ₹721.85, -24.7% from the pivot | no | clear uptrend, vs market, base length, breakout volume |
| Double bottom | 2026-04-21 | Breakout on 2026-06-18 over the pivot ₹745.00 on volume +1930.2% vs normal; last close ₹721.85, -3.1% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-04-21 | Breakout on 2026-06-18 over the pivot ₹766.90 on volume +1930.2% vs normal; last close ₹721.85, -5.9% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
