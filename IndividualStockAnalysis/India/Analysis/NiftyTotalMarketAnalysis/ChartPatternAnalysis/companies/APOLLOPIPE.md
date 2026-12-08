# APOLLOPIPE — APOLLO PIPES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-19 over the pivot ₹560.00 on volume +418.2% vs normal; last close ₹477.90, -14.7% from the pivot.** Does not qualify — fails flat depth.

![weekly chart with the general market](../charts/APOLLOPIPE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,132). It ranks 1,132 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +61.6%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹477.90 | ₹668.80 | ₹252.10 | 28.5% | ₹500.83 | ₹516.22 | 302,697 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-07-08 | ₹464.00 |
| base high ₹560.00 | 2026-08-18 | ₹560.00 |
| Pivot | 2026-08-18 | ₹560.00 |
| Breakout | 2026-08-19 | ₹576.45 |
| Last close | 2026-12-07 | ₹477.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 119.8% from ₹252.10 (2026-01-21) to ₹554.00 (2026-05-21) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 6.5%, 5.5%, 7.7%, 6.4%, 5.0%, 18.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-25) traded 19.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-21); 1 such down week(s) (2026-08-14) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 62 sessions (12.4 weeks) from 2026-05-21 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.1% from the base's high ₹560.00 to its low ₹464.00 (2026-07-08) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +4.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +81.8% from the double bottom pivot ₹304.70 (breakout 2026-02-06) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +418.2% against the 50-day average on 2026-08-19 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹576.45, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-10 | Breakout on 2026-08-05 over the pivot ₹533.60 on volume +468.0% vs normal; last close ₹477.90, -10.4% from the pivot | no | second length, market new lows |
| Double bottom | 2026-05-21 | Breakout on 2026-07-10 over the pivot ₹498.45 on volume +22.4% vs normal; last close ₹477.90, -4.1% from the pivot | no | vs market, base length, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-21 over the pivot ₹540.15 on volume -51.4% vs normal; last close ₹477.90, -11.5% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-03-11 | Breakout on 2026-05-07 over the pivot ₹489.90 on volume -5.8% vs normal; last close ₹477.90, -2.4% from the pivot | no | clear uptrend, flat depth, sideways, breakout volume |
| Base on top of base | 2026-02-09 | Breakout on 2026-02-27 over the pivot ₹353.20 on volume +29.2% vs normal; last close ₹477.90, +35.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume |
| Double bottom | 2025-12-10 | Breakout on 2026-02-06 over the pivot ₹304.70 on volume +4340.8% vs normal; last close ₹477.90, +56.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
