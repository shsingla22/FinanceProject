# BETA — BETA DRUGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-07-10 over the pivot ₹2,250.00 on volume +178.4% vs normal; last close ₹1,769.30, -21.4% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, pole gain, flag volume.

![weekly chart with the general market](../charts/BETA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,123). It ranks 1,123 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,769.30 | ₹2,807.90 | ₹990.10 | 37.0% | ₹1,796.76 | ₹1,978.32 | 50,490 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹1,171.10 | 2026-05-18 | ₹1,171.10 |
| flag top +92% | 2026-06-22 | ₹2,250.00 |
| flag low −12% | 2026-07-08 | ₹1,980.00 |
| Pivot | 2026-06-22 | ₹2,250.00 |
| Breakout | 2026-07-10 | ₹2,366.80 |
| Last close | 2026-12-07 | ₹1,769.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 127.2% from ₹990.10 (2026-02-25) to ₹2,250.00 (2026-06-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.4%; the stock's usual weekly range 9.1%); ranges 9.5%, 8.0%, 17.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 117.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-12, 2026-06-19, 2026-06-25, 2026-07-10); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 92.1% from ₹1,171.10 (2026-05-18) to ₹2,250.00 (2026-06-22) | ❌ **fail** |
| Pole · core | … in 4–8 weeks. | 24 sessions (4.8 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 12.0% from the top ₹2,250.00 to the flag's low ₹1,980.00 (2026-07-08) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.6 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 77.9% of the pole's | ❌ **fail** |
| Flag | Tight closes at the flag. | the flag's 3 weekly closes lie within 13.2% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-06-22) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +178.4% against the 50-day average on 2026-07-10 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,366.80, +5.2% over the pivot, in the upper half of the day's range | ✅ pass |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
