# TIRUMALCHM — THIRUMALAI CHEMICALS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹132.79 is 13.2% above the last close ₹117.27.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth.

![weekly chart with the general market](../charts/TIRUMALCHM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,191). It ranks 1,191 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -49.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹117.27 | ₹251.01 | ₹112.20 | 53.3% | ₹123.17 | ₹153.34 | 334,684 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹132.79 | 2026-11-05 | ₹132.79 |
| low −16% | 2026-12-07 | ₹112.20 |
| Pivot | 2026-11-05 | ₹132.79 |
| Last close | 2026-12-07 | ₹117.27 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 54.3% under the year's high ₹290.80 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 17.5% from ₹113.06 (2026-11-02) to ₹132.79 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.2%); ranges 16.6%, 8.0%, 5.8%, 3.5%, 7.0%, 6.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 76.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.5% from the base's high ₹132.79 to its low ₹112.20 (2026-12-07) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -4.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-16 | Breakout on 2026-05-04 over the pivot ₹208.56 on volume +46.6% vs normal; last close ₹117.27, -43.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-02-10 | Breakout on 2026-04-16 over the pivot ₹197.00 on volume +23.8% vs normal; last close ₹117.27, -40.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Flat base | 2026-03-18 | Breakout on 2026-04-16 over the pivot ₹197.00 on volume +23.8% vs normal; last close ₹117.27, -40.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, flat depth, sideways, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
