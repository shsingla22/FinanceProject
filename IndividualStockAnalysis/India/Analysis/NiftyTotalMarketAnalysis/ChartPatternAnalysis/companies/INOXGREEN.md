# INOXGREEN — Inox Green Energy Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹127.88 is 15.0% above the last close ₹111.20.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/INOXGREEN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -49.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹111.20 | ₹221.41 | ₹100.26 | 49.8% | ₹114.46 | ₹158.84 | 5,286,070 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹127.88 | 2026-11-05 | ₹127.88 |
| low −17% | 2026-12-03 | ₹105.78 |
| Pivot | 2026-11-05 | ₹127.88 |
| Last close | 2026-12-07 | ₹111.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 53.8% under the year's high ₹277.02 (2025-11-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.5% from ₹100.26 (2026-10-30) to ₹127.88 (2026-11-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 21.5%, 8.3%, 9.2%, 12.2%, 7.0%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 18.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.3% from the base's high ₹127.88 to its low ₹105.78 (2026-12-03) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -10.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -31.8% from the double bottom pivot ₹187.44 (breakout 2026-06-12) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-05 | Breakout on 2026-06-22 over the pivot ₹202.45 on volume +9.2% vs normal; last close ₹111.20, -45.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-05-07 | Breakout on 2026-06-12 over the pivot ₹187.44 on volume +95.8% vs normal; last close ₹111.20, -40.7% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Flat base | 2026-03-20 | Breakout on 2026-04-21 over the pivot ₹166.81 on volume +106.0% vs normal; last close ₹111.20, -33.3% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
