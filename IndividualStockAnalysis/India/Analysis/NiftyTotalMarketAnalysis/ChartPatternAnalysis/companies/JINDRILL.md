# JINDRILL — JINDAL DRILLING IND. LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-09-08 over the pivot ₹673.55 on volume -68.9% vs normal; last close ₹510.75, -24.2% from the pivot — since fallen below the base's last low.** Does not qualify — fails three pullbacks, market pullbacks, breakout volume.

![weekly chart with the general market](../charts/JINDRILL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,240). It ranks 1,240 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -7.1%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹510.75 | ₹704.40 | ₹440.10 | 27.5% | ₹521.98 | ₹579.32 | 481,176 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-07-09 | ₹659.40 |
| −13% | 2026-07-29 | ₹576.00 |
| high 2 | 2026-08-07 | ₹642.40 |
| −10% | 2026-08-17 | ₹579.75 |
| high 3 | 2026-08-18 | ₹673.55 |
| −10% | 2026-09-01 | ₹606.00 |
| Pivot | 2026-08-18 | ₹673.55 |
| Breakout | 2026-09-08 | ₹678.00 |
| Last close | 2026-12-07 | ₹510.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 4.9% under the year's high ₹693.50 (2026-05-19); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 49.8% from ₹440.10 (2026-03-02) to ₹659.40 (2026-07-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 10.0%, 11.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-14) traded 8.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 12.6% (2026-07-09 → 2026-07-29); 9.8% (2026-08-07 → 2026-08-17); 10.0% (2026-08-18 → 2026-09-01) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹576.00 → ₹579.75 → ₹606.00 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +1.2%; -0.6%; -0.6% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a flat base broke out on 2026-05-13, +9.4% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 8.6 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | -68.9% against the 50-day average on 2026-09-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹678.00, +0.7% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-09 | Breakout on 2026-08-18 over the pivot ₹642.40 on volume +1776.2% vs normal; last close ₹510.75, -20.5% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk |
| Flat base | 2026-04-07 | Breakout on 2026-05-13 over the pivot ₹602.70 on volume +1252.8% vs normal; last close ₹510.75, -15.3% from the pivot | no | clear uptrend, flat length, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
