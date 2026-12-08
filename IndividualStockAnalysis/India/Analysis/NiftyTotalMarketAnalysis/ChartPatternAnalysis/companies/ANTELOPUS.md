# ANTELOPUS — ANTELOPUS SELAN ENRGY LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-10-23 over the pivot ₹1,127.50 on volume +64.0% vs normal; last close ₹834.45, -26.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails market pullbacks.

![weekly chart with the general market](../charts/ANTELOPUS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 887). It ranks 887 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +105.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹834.45 | ₹1,290.90 | ₹357.00 | 35.4% | ₹933.80 | ₹900.77 | 518,950 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-08-18 | ₹866.85 |
| −11% | 2026-08-26 | ₹773.70 |
| high 2 | 2026-09-03 | ₹1,075.10 |
| −14% | 2026-09-04 | ₹925.20 |
| high 3 | 2026-09-08 | ₹1,127.50 |
| −15% | 2026-10-21 | ₹962.00 |
| Pivot | 2026-09-08 | ₹1,127.50 |
| Breakout | 2026-10-23 | ₹1,136.40 |
| Last close | 2026-12-07 | ₹834.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 7.2% under the year's high ₹933.65 (2026-06-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 142.8% from ₹357.00 (2026-01-13) to ₹866.85 (2026-08-18) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 6.7%; the stock's usual weekly range 11.2%); ranges 17.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-28) traded 1.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-11); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 10.7% (2026-08-18 → 2026-08-26); 13.9% (2026-09-03 → 2026-09-04); 14.7% (2026-09-08 → 2026-10-21) | ✅ pass |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹773.70 → ₹925.20 → ₹962.00 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +0.4%; +0.0%; -5.5% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-06-01, +7.7% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 9.0 weeks | ✅ pass |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +64.0% against the 50-day average on 2026-10-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,136.40, +0.8% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-28 | Breakout on 2026-09-02 over the pivot ₹866.85 on volume +8906.8% vs normal; last close ₹834.45, -3.7% from the pivot | no | vs market, base length, upper half, above 10wk |
| Flat base | 2026-07-28 | Breakout on 2026-09-02 over the pivot ₹919.30 on volume +8906.8% vs normal; last close ₹834.45, -9.2% from the pivot | no | flat depth |
| Base on top of base | 2026-05-04 | Breakout on 2026-06-01 over the pivot ₹805.00 on volume -64.4% vs normal; last close ₹834.45, +3.7% from the pivot | no | clear uptrend, second length, market new lows, breakout volume |
| Flat base | 2026-04-07 | Breakout on 2026-05-04 over the pivot ₹706.35 on volume -30.5% vs normal; last close ₹834.45, +18.1% from the pivot | no | clear uptrend, flat length, flat depth, breakout volume |
| Flat base | 2025-12-15 | Breakout on 2026-01-16 over the pivot ₹444.90 on volume +5525.6% vs normal; last close ₹834.45, +87.6% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
