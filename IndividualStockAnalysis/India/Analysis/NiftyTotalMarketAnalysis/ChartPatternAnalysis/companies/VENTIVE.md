# VENTIVE — VENTIVE HOSPITALITY LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-01-06 over the pivot ₹767.60 on volume +306.4% vs normal; last close ₹523.95, -31.7% from the pivot — since fallen below the base's last low.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/VENTIVE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 504). Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.0%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹523.95 | ₹793.95 | ₹521.30 | 34.0% | ₹542.75 | ₹583.80 | 61,526 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −10% | 2025-12-19 | ₹690.00 |
| base high ₹767.60 | 2025-12-31 | ₹767.60 |
| Pivot | 2025-12-31 | ₹767.60 |
| Breakout | 2026-01-06 | ₹769.10 |
| Last close | 2026-12-07 | ₹523.95 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.9% under the year's high ₹840.00 (2025-05-13); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 46.2% from ₹523.40 (2025-03-03) to ₹765.00 (2025-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.9%; the stock's usual weekly range 8.2%); ranges 4.3%, 5.7%, 4.3%, 4.8%, 7.8%, 5.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2025-11-28) traded 75.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2025-12-26, 2026-01-02, 2026-01-09); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 35 sessions (7.0 weeks) from 2025-11-17 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.1% from the base's high ₹767.60 to its low ₹690.00 (2025-12-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +306.4% against the 50-day average on 2026-01-06 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹769.10, +0.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-02-03 | Right side of the W forming for 208 sessions; pivot ₹697.90 is 33.2% above the last close ₹523.95 | no | clear uptrend, base length, second bottom |
| Flat base | 2026-08-25 | Flat base forming for 71 sessions; pivot ₹610.00 is 16.4% above the last close ₹523.95 | no | clear uptrend, prior uptrend |
| Double bottom | 2025-09-23 | Breakout on 2026-02-05 over the pivot ₹775.00 on volume +1.5% vs normal; last close ₹523.95, -32.4% from the pivot | no | vs market, second bottom, breakout volume |
| Double bottom | 2025-10-20 | Breakout on 2025-12-31 over the pivot ₹748.00 on volume +193.6% vs normal; last close ₹523.95, -30.0% from the pivot | no | depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
