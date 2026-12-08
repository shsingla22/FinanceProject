# POLYMED — Poly Medicure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹1,705.60 is 4.0% above the last close ₹1,640.20.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/POLYMED.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -15.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,640.20 | ₹1,952.30 | ₹1,182.00 | 16.0% | ₹1,582.01 | ₹1,626.27 | 90,201 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,705.60 | 2026-11-12 | ₹1,705.60 |
| low −10% | 2026-12-04 | ₹1,542.60 |
| Pivot | 2026-11-12 | ₹1,705.60 |
| Last close | 2026-12-07 | ₹1,640.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.6% under the year's high ₹2,094.30 (2025-11-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.3% from ₹1,182.00 (2026-03-30) to ₹1,705.60 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.6%, 4.0%, 4.0%, 5.6%, 5.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 57.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.6% from the base's high ₹1,705.60 to its low ₹1,542.60 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-03 | Breakout on 2026-08-11 over the pivot ₹1,818.90 on volume +571.5% vs normal; last close ₹1,640.20, -9.8% from the pivot | no | clear uptrend |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-05 over the pivot ₹1,555.50 on volume +0.4% vs normal; last close ₹1,640.20, +5.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-03-04 | Breakout on 2026-04-08 over the pivot ₹1,415.00 on volume -32.3% vs normal; last close ₹1,640.20, +15.9% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
