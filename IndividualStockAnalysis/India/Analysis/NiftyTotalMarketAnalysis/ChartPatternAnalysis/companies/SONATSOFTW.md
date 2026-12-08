# SONATSOFTW — Sonata Software Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹264.50 is 13.0% above the last close ₹234.17.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways.

![weekly chart with the general market](../charts/SONATSOFTW.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -34.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹234.17 | ₹374.80 | ₹207.15 | 37.5% | ₹235.60 | ₹269.44 | 1,244,706 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹264.50 | 2026-11-11 | ₹264.50 |
| low −17% | 2026-12-04 | ₹220.80 |
| Pivot | 2026-11-11 | ₹264.50 |
| Last close | 2026-12-07 | ₹234.17 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.0% under the year's high ₹400.50 (2025-11-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.7% from ₹207.15 (2026-03-30) to ₹264.50 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 10.6%, 9.4%, 3.6%, 6.2%, 5.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 55.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 16.5% from the base's high ₹264.50 to its low ₹220.80 (2026-12-04) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -9.5% from the double bottom pivot ₹292.40 (breakout 2026-06-16) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-16 | Breakout on 2026-08-03 over the pivot ₹329.50 on volume +80.2% vs normal; last close ₹234.17, -28.9% from the pivot — since fallen below the base's last low (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, on top, market new lows |
| Cup with handle | 2026-06-18 | Breakout on 2026-07-13 over the pivot ₹294.00 on volume +864.1% vs normal; last close ₹234.17, -20.4% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge |
| Double bottom | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹292.40 on volume +1292.9% vs normal; last close ₹234.17, -19.9% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-16 over the pivot ₹307.90 on volume +1292.9% vs normal; last close ₹234.17, -23.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows |
| Flat base | 2026-04-16 | Breakout on 2026-05-08 over the pivot ₹291.40 on volume +2228.2% vs normal; last close ₹234.17, -19.6% from the pivot — since fallen below the base's last low | no | clear uptrend, flat length |
| Cup with handle | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹370.85 on volume +337.2% vs normal; last close ₹234.17, -36.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk |
| Double bottom | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹370.85 on volume +337.2% vs normal; last close ₹234.17, -36.9% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
