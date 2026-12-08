# UNIVCABLES — UNIVERSAL CABLES LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-06-22 over the pivot ₹1,328.30 on volume +45.4% vs normal; last close ₹1,081.10, -18.6% from the pivot — since fallen below the base's last low.** Does not qualify — fails flag volume.

![weekly chart with the general market](../charts/UNIVCABLES.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 856). It ranks 856 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +12.5%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,081.10 | ₹1,774.90 | ₹576.00 | 39.1% | ₹1,229.61 | ₹1,307.71 | 122,142 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹624.05 | 2026-03-30 | ₹624.05 |
| flag top +109% | 2026-06-03 | ₹1,302.50 |
| flag low −14% | 2026-06-11 | ₹1,121.30 |
| Pivot | 2026-06-19 | ₹1,328.30 |
| Breakout | 2026-06-22 | ₹1,348.90 |
| Last close | 2026-12-07 | ₹1,081.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 126.1% from ₹576.00 (2026-03-16) to ₹1,302.50 (2026-06-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 17.8%, 11.9%, 13.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-06-12) traded 63.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-10, 2026-05-08, 2026-05-29, 2026-06-05); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 108.7% from ₹624.05 (2026-03-30) to ₹1,302.50 (2026-06-03) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 42 sessions (8.4 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 13.9% from the top ₹1,302.50 to the flag's low ₹1,121.30 (2026-06-11) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.6 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 94.4% of the pole's | ❌ **fail** |
| Flag | Tight closes at the flag. | the flag's 3 weekly closes lie within 8.2% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-06-03) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +45.4% against the 50-day average on 2026-06-22 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,348.90, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-05-08 | Breakout on 2026-06-02 over the pivot ₹1,239.00 on volume +326.0% vs normal; last close ₹1,081.10, -12.7% from the pivot | no | flag volume |
| Cup with handle | 2026-01-05 | Breakout on 2026-05-04 over the pivot ₹885.45 on volume +1062.6% vs normal; last close ₹1,081.10, +22.1% from the pivot | no | vs market, no wedge |
| Double bottom | 2025-11-20 | Breakout on 2026-01-01 over the pivot ₹938.70 on volume +95.3% vs normal; last close ₹1,081.10, +15.2% from the pivot | no | vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
