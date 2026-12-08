# UFBL — UNITED FOODBRANDS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-08-05 over the pivot ₹763.35 on volume -19.5% vs normal; last close ₹480.70, -37.0% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules).** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/UFBL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,059). It ranks 1,059 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +161.7%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹480.70 | ₹850.00 | ₹172.34 | 43.5% | ₹572.94 | ₹643.49 | 35,632 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹295.00 | 2026-05-19 | ₹295.00 |
| flag top +159% | 2026-07-10 | ₹763.35 |
| flag low −18% | 2026-07-22 | ₹623.10 |
| Pivot | 2026-07-10 | ₹763.35 |
| Breakout | 2026-08-05 | ₹771.85 |
| Last close | 2026-12-07 | ₹480.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 342.9% from ₹172.34 (2026-01-30) to ₹763.35 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 6.4%; the stock's usual weekly range 10.6%); ranges 11.1%, 8.7%, 11.4%, 8.0%, 18.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 52.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-08-07); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 158.8% from ₹295.00 (2026-05-19) to ₹763.35 (2026-07-10) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 36 sessions (7.2 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 18.4% from the top ₹763.35 to the flag's low ₹623.10 (2026-07-22) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 3.6 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 23.6% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 5 weekly closes lie within 19.7% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-10) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -19.5% against the 50-day average on 2026-08-05 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹771.85, +1.1% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-08-29 | Breakout on 2026-04-10 over the pivot ₹275.69 on volume +2.7% vs normal; last close ₹480.70, +74.4% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, handle drop, breakout volume |
| Double bottom | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹242.00 on volume +92.0% vs normal; last close ₹480.70, +98.6% from the pivot | no | clear uptrend, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
