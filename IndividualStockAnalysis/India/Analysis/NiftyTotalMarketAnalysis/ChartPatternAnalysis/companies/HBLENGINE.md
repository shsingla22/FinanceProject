# HBLENGINE — HBL Engineering Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 22 sessions; pivot ₹865.00 is 17.6% above the last close ₹735.55.** Does not qualify — fails clear uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/HBLENGINE.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -15.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹735.55 | ₹984.90 | ₹613.00 | 25.3% | ₹770.79 | ₹760.15 | 2,244,072 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹865.00 | 2026-11-05 | ₹865.00 |
| low −16% | 2026-11-30 | ₹726.35 |
| Pivot | 2026-11-05 | ₹865.00 |
| Last close | 2026-12-07 | ₹735.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.9% under the year's high ₹1,122.00 (2025-11-10) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.1% from ₹613.00 (2026-03-30) to ₹865.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 11.3%, 5.6%, 8.0%, 4.3%, 6.2%, 1.2% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 11.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 22 sessions (4.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.0% from the base's high ₹865.00 to its low ₹726.35 (2026-11-30) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +4.2% from the cup with handle pivot ₹829.90 (breakout 2026-10-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-16 | Breakout on 2026-11-05 over the pivot ₹842.00 on volume -30.8% vs normal; last close ₹735.55, -12.6% from the pivot — since fallen below the base's last low | no | clear uptrend, on top, second length, market new lows, breakout volume |
| Cup with handle | 2026-06-25 | Breakout on 2026-10-16 over the pivot ₹829.90 on volume +2154.0% vs normal; last close ₹735.55, -11.4% from the pivot | no | clear uptrend, vs market, upper half, above 10wk, handle drop |
| Base on top of base | 2026-09-25 | Breakout on 2026-10-16 over the pivot ₹829.90 on volume +2154.0% vs normal; last close ₹735.55, -11.4% from the pivot | no | clear uptrend, on top, second length |
| Flat base | 2026-08-05 | Breakout on 2026-09-25 over the pivot ₹786.40 on volume +240.3% vs normal; last close ₹735.55, -6.5% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
