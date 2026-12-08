# GREENPLY — GREENPLY INDUSTRIES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹284.00 is 9.1% above the last close ₹260.25.** Does not qualify — fails clear uptrend, flat length.

![weekly chart with the general market](../charts/GREENPLY.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 953). It ranks 953 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.3%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹260.25 | ₹334.40 | ₹176.42 | 22.2% | ₹279.26 | ₹287.81 | 224,715 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹284.00 | 2026-11-16 | ₹284.00 |
| low −9% | 2026-12-03 | ₹257.10 |
| Pivot | 2026-11-16 | ₹284.00 |
| Last close | 2026-12-07 | ₹260.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.1% under the year's high ₹334.40 (2026-07-22) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 61.0% from ₹176.42 (2026-03-30) to ₹284.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 4 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 9.2%, 3.5%, 6.3%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 7.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.5% from the base's high ₹284.00 to its low ₹257.10 (2026-12-03) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.4% from the double bottom pivot ₹285.00 (breakout 2026-06-05) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-07 | Breakout on 2026-10-05 over the pivot ₹306.80 on volume -8.5% vs normal; last close ₹260.25, -15.2% from the pivot (another base of the same kind, from 2026-07-22, broke out the same day) | no | vs market, base length, breakout volume |
| Base on top of base | 2026-07-06 | Breakout on 2026-07-22 over the pivot ₹329.00 on volume +44.4% vs normal; last close ₹260.25, -20.9% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows |
| Base on top of base | 2026-06-05 | Breakout on 2026-07-06 over the pivot ₹317.10 on volume -83.5% vs normal; last close ₹260.25, -17.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, market new lows, breakout volume |
| Double bottom | 2026-04-29 | Breakout on 2026-06-05 over the pivot ₹285.00 on volume -20.4% vs normal; last close ₹260.25, -8.7% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
