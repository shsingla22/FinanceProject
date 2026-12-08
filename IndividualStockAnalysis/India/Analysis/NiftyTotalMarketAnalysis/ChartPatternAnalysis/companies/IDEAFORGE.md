# IDEAFORGE — IDEAFORGE TECHNO LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-06-04 over the pivot ₹888.00 on volume -75.0% vs normal; last close ₹899.60, +1.3% from the pivot.** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/IDEAFORGE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 951). It ranks 951 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +94.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹899.60 | ₹992.25 | ₹366.00 | 9.3% | ₹734.13 | ₹796.75 | 419,030 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹366.00 | 2026-03-30 | ₹366.00 |
| flag top +143% | 2026-05-15 | ₹888.00 |
| flag low −18% | 2026-05-21 | ₹727.00 |
| Pivot | 2026-05-15 | ₹888.00 |
| Breakout | 2026-06-04 | ₹900.00 |
| Last close | 2026-12-07 | ₹899.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 142.6% from ₹366.00 (2026-03-30) to ₹888.00 (2026-05-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.7%; the stock's usual weekly range 9.4%); ranges 20.5%, 13.9%, 8.5%, 17.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-22) traded 68.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-24, 2026-05-08); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 142.6% from ₹366.00 (2026-03-30) to ₹888.00 (2026-05-15) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 30 sessions (6.0 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 18.1% from the top ₹888.00 to the flag's low ₹727.00 (2026-05-21) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.6 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 19.1% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 4 weekly closes lie within 21.8% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-05-15) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -75.0% against the 50-day average on 2026-06-04 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹900.00, +1.4% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Ascending base | 2026-05-11 | Breakout on 2026-06-04 over the pivot ₹882.00 on volume -75.0% vs normal; last close ₹899.60, +2.0% from the pivot | no | market pullbacks, breakout volume |
| Double bottom | 2025-12-22 | Breakout on 2026-04-22 over the pivot ₹494.75 on volume +1284.2% vs normal; last close ₹899.60, +81.8% from the pivot (another base of the same kind, from 2025-11-17, broke out the same day) | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
