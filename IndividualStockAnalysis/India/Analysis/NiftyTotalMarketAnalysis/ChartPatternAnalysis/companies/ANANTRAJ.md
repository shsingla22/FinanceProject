# ANANTRAJ — Anant Raj Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹488.00 is 7.3% above the last close ₹454.60.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/ANANTRAJ.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -20.6%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹454.60 | ₹649.00 | ₹403.00 | 29.9% | ₹472.64 | ₹544.60 | 1,636,146 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹488.00 | 2026-11-12 | ₹488.00 |
| low −10% | 2026-11-23 | ₹439.05 |
| Pivot | 2026-11-12 | ₹488.00 |
| Last close | 2026-12-07 | ₹454.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.8% under the year's high ₹649.00 (2026-08-20) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹403.00 (2026-03-30) to ₹488.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 8.5%, 6.7%, 3.7%, 4.1%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 33.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.0% from the base's high ₹488.00 to its low ₹439.05 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-04 | Breakout on 2026-07-20 over the pivot ₹598.80 on volume +29.3% vs normal; last close ₹454.60, -24.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Flat base | 2026-05-07 | Breakout on 2026-06-04 over the pivot ₹564.85 on volume +347.7% vs normal; last close ₹454.60, -19.5% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
