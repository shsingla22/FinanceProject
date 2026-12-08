# SUDEEPPHRM — Sudeep Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-05 over the pivot ₹913.95 on volume +428.2% vs normal; last close ₹1,450.20, +58.7% from the pivot.** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/SUDEEPPHRM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +99.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,450.20 | ₹1,540.10 | ₹524.05 | 5.8% | ₹1,191.08 | ₹1,037.42 | 295,830 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-07-07 | ₹788.35 |
| base high ₹913.95 | 2026-08-03 | ₹913.95 |
| Pivot | 2026-08-03 | ₹913.95 |
| Breakout | 2026-08-05 | ₹958.95 |
| Last close | 2026-12-07 | ₹1,450.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.4% from ₹524.05 (2026-01-21) to ₹882.40 (2026-06-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 9.4%, 12.9%, 9.7%, 10.0%, 7.6%, 20.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 33.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-06-17 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.7% from the base's high ₹913.95 to its low ₹788.35 (2026-07-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +428.2% against the 50-day average on 2026-08-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹958.95, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-08-31 over the pivot ₹1,180.00 on volume +22.6% vs normal; last close ₹1,450.20, +22.9% from the pivot | no | short advance, second length, market new lows, breakout volume |
| Base on top of base | 2026-06-01 | Breakout on 2026-06-15 over the pivot ₹816.35 on volume +676.1% vs normal; last close ₹1,450.20, +77.6% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-04-30 | Breakout on 2026-05-29 over the pivot ₹735.00 on volume +556.4% vs normal; last close ₹1,450.20, +97.3% from the pivot (the same base also meets the flat base rules) | no | on top, second length, market new lows |
| Flat base | 2026-02-19 | Breakout on 2026-04-30 over the pivot ₹707.00 on volume +25.6% vs normal; last close ₹1,450.20, +105.1% from the pivot | no | flat depth, breakout volume |
| Flat base | 2026-01-13 | Breakout on 2026-02-09 over the pivot ₹650.00; last close ₹1,450.20, +123.1% from the pivot | no | flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
