# ADANIENT — Adani Enterprises Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹2,785.80 is 6.6% above the last close ₹2,613.90.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/ADANIENT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +15.6%, Nifty 500 +1.3%, Nifty 100 +0.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,613.90 | ₹3,245.00 | ₹1,753.00 | 19.4% | ₹2,637.80 | ₹2,887.23 | 1,584,624 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,785.80 | 2026-11-05 | ₹2,785.80 |
| low −8% | 2026-12-03 | ₹2,570.00 |
| Pivot | 2026-11-05 | ₹2,785.80 |
| Last close | 2026-12-07 | ₹2,613.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.2% under the year's high ₹3,245.00 (2026-07-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.9% from ₹1,753.00 (2026-03-30) to ₹2,785.80 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 7.7%, 3.7%, 4.3%, 5.8%, 5.9%, 1.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 14.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.7% from the base's high ₹2,785.80 to its low ₹2,570.00 (2026-12-03) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.7% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-05 | Breakout on 2026-07-01 over the pivot ₹3,105.00 on volume +27.4% vs normal; last close ₹2,613.90, -15.8% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, breakout volume |
| Double bottom | 2026-01-05 | Breakout on 2026-04-23 over the pivot ₹2,288.00 on volume +47.4% vs normal; last close ₹2,613.90, +14.2% from the pivot | no | clear uptrend, prior uptrend, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
