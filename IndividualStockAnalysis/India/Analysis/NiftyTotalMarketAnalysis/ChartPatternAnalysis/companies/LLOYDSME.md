# LLOYDSME — Lloyds Metals And Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Ascending base: Breakout on 2026-07-20 over the pivot ₹1,888.60 on volume +30.5% vs normal; last close ₹1,512.80, -19.9% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, three pullbacks, breakout volume.

![weekly chart with the general market](../charts/LLOYDSME.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +24.0%, Nifty 500 +1.3%, Nifty Midcap 150 +2.0%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,512.80 | ₹2,125.00 | ₹1,042.90 | 28.8% | ₹1,717.04 | ₹1,797.58 | 444,342 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-03-11 | ₹1,223.80 |
| −8% | 2026-03-16 | ₹1,119.90 |
| high 2 | 2026-05-06 | ₹1,846.00 |
| −11% | 2026-05-20 | ₹1,636.10 |
| high 3 | 2026-05-27 | ₹1,888.60 |
| −12% | 2026-06-11 | ₹1,670.00 |
| Pivot | 2026-05-27 | ₹1,888.60 |
| Breakout | 2026-07-20 | ₹1,907.90 |
| Last close | 2026-12-07 | ₹1,512.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 24.1% under the year's high ₹1,612.00 (2025-07-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.9% from ₹957.10 (2025-03-04) to ₹1,223.80 (2026-03-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 5.9%, 3.7%, 7.1%, 7.2%, 6.6%, 5.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-03-13) traded 54.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-03-20); 1 such down week(s) (2026-05-08) | ❌ **fail** |
| Ascending base · core | Three 10%–20% pullbacks. | 8.5% (2026-03-11 → 2026-03-16); 11.4% (2026-05-06 → 2026-05-20); 11.6% (2026-05-27 → 2026-06-11) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹1,119.90 → ₹1,636.10 → ₹1,670.00 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -2.5%; -2.4%; -3.7% | ✅ pass |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a flat base broke out on 2025-12-23, -10.1% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 17.2 weeks | ✅ pass |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | +30.5% against the 50-day average on 2026-07-20 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,907.90, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-27 | Breakout on 2026-07-15 over the pivot ₹1,848.00 on volume +36.0% vs normal; last close ₹1,512.80, -18.1% from the pivot — since fallen below the base's last low | no | depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-05-27 | Breakout on 2026-07-15 over the pivot ₹1,848.00 on volume +36.0% vs normal; last close ₹1,512.80, -18.1% from the pivot — since fallen below the base's last low | no | depth, vs market, base length, second bottom, upper half, above 10wk, no wedge, breakout volume |
| Flat base | 2026-02-04 | Breakout on 2026-04-01 over the pivot ₹1,340.50 on volume +54.8% vs normal; last close ₹1,512.80, +12.9% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-02-04 | Breakout on 2026-03-25 over the pivot ₹1,304.00 on volume +42.3% vs normal; last close ₹1,512.80, +16.0% from the pivot | no | clear uptrend, base length |
| Flat base | 2025-10-10 | Breakout on 2025-12-23 over the pivot ₹1,361.50 on volume +71.9% vs normal; last close ₹1,512.80, +11.1% from the pivot | no | clear uptrend |
| Cup with handle | 2025-10-10 | Breakout on 2025-12-10 over the pivot ₹1,277.00 on volume +37.1% vs normal; last close ₹1,512.80, +18.5% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume |
| Double bottom | 2025-10-10 | Breakout on 2025-12-10 over the pivot ₹1,277.00 on volume +37.1% vs normal; last close ₹1,512.80, +18.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
