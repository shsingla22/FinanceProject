# JTLIND — JTL INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹82.71 is 13.4% above the last close ₹72.93.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/JTLIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 954). It ranks 954 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +11.2%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.93 | ₹94.00 | ₹40.25 | 22.4% | ₹76.82 | ₹78.67 | 3,153,020 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹82.71 | 2026-11-05 | ₹82.71 |
| low −14% | 2026-12-04 | ₹71.11 |
| Pivot | 2026-11-05 | ₹82.71 |
| Last close | 2026-12-07 | ₹72.93 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.0% under the year's high ₹94.00 (2026-09-02) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 105.5% from ₹40.25 (2026-03-30) to ₹82.71 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 6.6%; the stock's usual weekly range 10.9%); ranges 11.7%, 5.0%, 5.5%, 14.1%, 5.4%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 8.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.0% from the base's high ₹82.71 to its low ₹71.11 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +2.7% from the double bottom pivot ₹80.50 (breakout 2026-08-26) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-02 | Second base forming for 65 sessions; pivot ₹94.00 is 28.9% above the last close ₹72.93 | no | on top |
| Flat base | 2026-07-06 | Breakout on 2026-08-28 over the pivot ₹87.20 on volume +505.2% vs normal; last close ₹72.93, -16.4% from the pivot | no | flat depth |
| Double bottom | 2026-07-06 | Breakout on 2026-08-26 over the pivot ₹80.50 on volume +2.4% vs normal; last close ₹72.93, -9.4% from the pivot | no | vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
