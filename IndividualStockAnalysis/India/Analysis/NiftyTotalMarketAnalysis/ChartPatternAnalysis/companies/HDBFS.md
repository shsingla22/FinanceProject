# HDBFS — HDB Financial Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-29 over the pivot ₹749.85 on volume -35.3% vs normal; last close ₹502.00, -33.1% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, flat depth, breakout volume.

![weekly chart with the general market](../charts/HDBFS.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -34.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹502.00 | ₹796.70 | ₹494.15 | 37.0% | ₹534.38 | ₹635.50 | 1,040,256 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −18% | 2026-06-10 | ₹613.20 |
| base high ₹749.85 | 2026-06-25 | ₹749.85 |
| Pivot | 2026-06-25 | ₹749.85 |
| Breakout | 2026-06-29 | ₹752.25 |
| Last close | 2026-12-07 | ₹502.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.8% under the year's high ₹891.90 (2025-07-03) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 30.4% from ₹555.30 (2026-03-30) to ₹723.95 (2026-04-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 4.6%, 5.4%, 4.7%, 5.3%, 11.0%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-05) traded 33.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 49 sessions (9.8 weeks) from 2026-04-16 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 18.2% from the base's high ₹749.85 to its low ₹613.20 (2026-06-10) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -35.3% against the 50-day average on 2026-06-29 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹752.25, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-04-16 | Breakout on 2026-06-15 over the pivot ₹694.10 on volume +614.9% vs normal; last close ₹502.00, -27.7% from the pivot — since fallen below the base's last low | no | clear uptrend, depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
