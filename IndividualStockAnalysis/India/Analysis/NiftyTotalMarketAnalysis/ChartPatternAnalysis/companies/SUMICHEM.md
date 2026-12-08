# SUMICHEM — Sumitomo Chemical India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹365.05 is 1.3% above the last close ₹360.25.** Does not qualify — fails clear uptrend, prior uptrend, flat length.

![weekly chart with the general market](../charts/SUMICHEM.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -23.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹360.25 | ₹572.05 | ₹310.85 | 37.0% | ₹357.69 | ₹446.66 | 527,227 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2026-11-26 | ₹329.05 |
| base high ₹365.05 | 2026-12-07 | ₹365.05 |
| Pivot | 2026-12-07 | ₹365.05 |
| Last close | 2026-12-07 | ₹360.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 36.5% under the year's high ₹572.05 (2026-08-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.9% from ₹310.85 (2026-10-30) to ₹363.35 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.2%; the stock's usual weekly range 7.1%); ranges 8.3%, 5.7%, 4.6%, 8.6%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 51.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.9% from the base's high ₹365.05 to its low ₹329.05 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.9% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -28.7% from the double bottom pivot ₹509.95 (breakout 2026-07-10) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-09-19 | Breakout on 2026-08-10 over the pivot ₹551.90 on volume +72.3% vs normal; last close ₹360.25, -34.7% from the pivot — since fallen below the base's last low | no | saucer shallow, vs market, upper half, above 10wk, no wedge |
| Base on top of base | 2026-07-15 | Breakout on 2026-08-10 over the pivot ₹551.90 on volume +72.3% vs normal; last close ₹360.25, -34.7% from the pivot — since fallen below the base's last low (the same base also meets the ascending base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-05-07 | Breakout on 2026-07-10 over the pivot ₹509.95 on volume +108.4% vs normal; last close ₹360.25, -29.4% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-04-20 | Breakout on 2026-05-05 over the pivot ₹453.95 on volume +429.1% vs normal; last close ₹360.25, -20.6% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2026-01-06 | Breakout on 2026-04-20 over the pivot ₹443.10 on volume +31.4% vs normal; last close ₹360.25, -18.7% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume |
| Flat base | 2026-02-11 | Breakout on 2026-04-20 over the pivot ₹444.70 on volume +31.4% vs normal; last close ₹360.25, -19.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat depth, breakout volume |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹401.00 on volume -20.2% vs normal; last close ₹360.25, -10.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, base length, second bottom, upper half, above 10wk, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
