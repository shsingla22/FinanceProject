# NITINSPIN — NITIN SPINNERS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-20 over the pivot ₹697.15 on volume +539.5% vs normal; last close ₹748.55, +7.4% from the pivot.** Does not qualify — fails flat depth, sideways.

![weekly chart with the general market](../charts/NITINSPIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 971). It ranks 971 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +131.4%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹748.55 | ₹754.95 | ₹302.20 | 0.9% | ₹673.96 | ₹604.69 | 151,335 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −17% | 2026-10-01 | ₹579.00 |
| base high ₹697.15 | 2026-11-03 | ₹697.15 |
| Pivot | 2026-11-03 | ₹697.15 |
| Breakout | 2026-11-20 | ₹704.70 |
| Last close | 2026-12-07 | ₹748.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 120.2% from ₹302.20 (2026-01-21) to ₹665.50 (2026-09-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.5%; the stock's usual weekly range 7.5%); ranges 10.8%, 10.0%, 10.6%, 12.1%, 4.5%, 8.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 43.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-20); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 48 sessions (9.6 weeks) from 2026-09-10 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 16.9% from the base's high ₹697.15 to its low ₹579.00 (2026-10-01) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 16.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +10.6% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +54.3% from the cup with handle pivot ₹431.25 (breakout 2026-04-27) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +539.5% against the 50-day average on 2026-11-20 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹704.70, +1.1% over the pivot, in the lower half of the day's range | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-25 | Breakout on 2026-09-08 over the pivot ₹649.55 on volume +172.2% vs normal; last close ₹748.55, +15.2% from the pivot | no | second length, market new lows |
| Base on top of base | 2026-05-04 | Breakout on 2026-08-18 over the pivot ₹599.00 on volume +3132.7% vs normal; last close ₹748.55, +25.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows |
| Double bottom | 2026-07-01 | Breakout on 2026-08-05 over the pivot ₹574.45 on volume -39.2% vs normal; last close ₹748.55, +30.3% from the pivot | no | depth, vs market, base length, breakout volume |
| Cup with handle | 2026-02-20 | Breakout on 2026-04-27 over the pivot ₹431.25 on volume -38.6% vs normal; last close ₹748.55, +73.6% from the pivot | no | clear uptrend, rounded, base length, breakout volume |
| Base on top of base | 2026-02-19 | Breakout on 2026-04-27 over the pivot ₹431.25 on volume -38.6% vs normal; last close ₹748.55, +73.6% from the pivot | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-01-27 | Breakout on 2026-02-19 over the pivot ₹374.00 on volume +9050.8% vs normal; last close ₹748.55, +100.1% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows |
| Double bottom | 2025-10-23 | Breakout on 2026-01-27 over the pivot ₹329.85 on volume +249.4% vs normal; last close ₹748.55, +126.9% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
