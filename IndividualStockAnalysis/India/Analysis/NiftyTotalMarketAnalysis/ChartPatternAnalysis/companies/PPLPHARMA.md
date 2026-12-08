# PPLPHARMA — Piramal Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹256.90 is 0.7% above the last close ₹255.08.** Does not qualify — fails flat length.

![weekly chart with the general market](../charts/PPLPHARMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +38.0%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹255.08 | ₹256.90 | ₹132.30 | 0.7% | ₹228.97 | ₹203.18 | 10,265,194 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-11-25 | ₹220.47 |
| base high ₹256.90 | 2026-12-03 | ₹256.90 |
| Pivot | 2026-12-03 | ₹256.90 |
| Last close | 2026-12-07 | ₹255.08 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 91.9% from ₹132.30 (2026-03-23) to ₹253.90 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.2%, 9.1%, 10.4%, 3.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 213.8% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-11-27) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.2% from the base's high ₹256.90 to its low ₹220.47 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +5.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-10 | Breakout on 2026-09-08 over the pivot ₹221.80 on volume +205.6% vs normal; last close ₹255.08, +15.0% from the pivot | no | clear uptrend, market new lows |
| Flat base | 2026-05-07 | Breakout on 2026-08-05 over the pivot ₹203.95 on volume +10.8% vs normal; last close ₹255.08, +25.1% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
