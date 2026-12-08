# PGHH — P&G HYGIENE & HEALTH CARE

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 34 sessions; pivot ₹7,312.00 is 3.6% above the last close ₹7,060.50.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/PGHH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 338). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -44.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,060.50 | ₹13,156.00 | ₹6,579.00 | 46.3% | ₹7,019.65 | ₹7,993.48 | 15,274 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-10-23 | ₹6,679.50 |
| base high ₹7,312.00 | 2026-11-25 | ₹7,312.00 |
| Pivot | 2026-11-25 | ₹7,312.00 |
| Last close | 2026-12-07 | ₹7,060.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.4% under the year's high ₹14,352.00 (2025-10-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.5% from ₹6,579.00 (2026-10-01) to ₹7,268.00 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 5.5%, 5.0%, 6.8%, 3.6%, 2.9%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 60.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 8.7% from the base's high ₹7,312.00 to its low ₹6,679.50 (2026-10-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.7% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
