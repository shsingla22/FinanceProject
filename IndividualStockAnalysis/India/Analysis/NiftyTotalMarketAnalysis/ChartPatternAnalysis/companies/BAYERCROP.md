# BAYERCROP — Bayer Cropscience Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 36 sessions; pivot ₹3,688.80 is 9.1% above the last close ₹3,380.50.** Does not qualify — fails clear uptrend, prior uptrend.

![weekly chart with the general market](../charts/BAYERCROP.png)

**The market around it.** Its size segment is the Nifty 500. Over the last year: the stock -26.6%, Nifty 500 +1.3%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,380.50 | ₹5,063.00 | ₹3,226.10 | 33.2% | ₹3,408.95 | ₹3,878.17 | 48,973 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,688.80 | 2026-10-15 | ₹3,688.80 |
| low −13% | 2026-11-04 | ₹3,226.10 |
| Pivot | 2026-10-15 | ₹3,688.80 |
| Last close | 2026-12-07 | ₹3,380.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.4% under the year's high ₹5,149.90 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.6% from ₹3,366.30 (2026-10-08) to ₹3,688.80 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 5.2%, 7.4%, 4.4%, 2.6%, 3.4%, 1.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 44.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-11-20) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 36 sessions (7.2 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.5% from the base's high ₹3,688.80 to its low ₹3,226.10 (2026-11-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-12 | Breakout on 2026-04-15 over the pivot ₹4,966.80 on volume +8.4% vs normal; last close ₹3,380.50, -31.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-03-20 | Breakout on 2026-04-08 over the pivot ₹4,790.00 on volume +6.9% vs normal; last close ₹3,380.50, -29.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, breakout volume |
| Double bottom | 2026-02-12 | Breakout on 2026-03-20 over the pivot ₹4,639.70 on volume +444.6% vs normal; last close ₹3,380.50, -27.1% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, base length, second bottom, upper half, above 10wk |
| Double bottom | 2025-10-17 | Breakout on 2026-02-09 over the pivot ₹4,619.00 on volume +15.6% vs normal; last close ₹3,380.50, -26.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, breakout volume |
| Flat base | 2025-12-29 | Breakout on 2026-02-09 over the pivot ₹4,619.00 on volume +15.6% vs normal; last close ₹3,380.50, -26.8% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
