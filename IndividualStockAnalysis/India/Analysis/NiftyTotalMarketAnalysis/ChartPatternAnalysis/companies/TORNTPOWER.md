# TORNTPOWER — Torrent Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹1,283.00 is 9.5% above the last close ₹1,171.30.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/TORNTPOWER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -10.4%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,171.30 | ₹1,824.10 | ₹1,147.50 | 35.8% | ₹1,196.73 | ₹1,303.08 | 293,984 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,283.00 | 2026-11-09 | ₹1,283.00 |
| low −10% | 2026-11-27 | ₹1,149.00 |
| Pivot | 2026-11-09 | ₹1,283.00 |
| Last close | 2026-12-07 | ₹1,171.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.7% under the year's high ₹1,824.10 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹1,147.50 (2026-10-26) to ₹1,283.00 (2026-11-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.3%, 2.8%, 7.5%, 3.0%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 9.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.4% from the base's high ₹1,283.00 to its low ₹1,149.00 (2026-11-27) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-18 | Breakout on 2026-04-20 over the pivot ₹1,605.00 on volume +109.0% vs normal; last close ₹1,171.30, -27.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-02-27 | Breakout on 2026-04-17 over the pivot ₹1,523.60 on volume +41.0% vs normal; last close ₹1,171.30, -23.1% from the pivot | no | base length |
| Saucer with handle | 2025-04-16 | Breakout on 2026-02-18 over the pivot ₹1,506.00 on volume +113.5% vs normal; last close ₹1,171.30, -22.2% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, shakeout, upper half, no wedge |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-05 over the pivot ₹1,411.90 on volume +96.9% vs normal; last close ₹1,171.30, -17.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Flat base | 2025-08-13 | Breakout on 2026-01-02 over the pivot ₹1,376.00 on volume +366.0% vs normal; last close ₹1,171.30, -14.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend |
| Base on top of base | 2025-11-03 | Breakout on 2026-01-02 over the pivot ₹1,352.50 on volume +366.0% vs normal; last close ₹1,171.30, -13.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
