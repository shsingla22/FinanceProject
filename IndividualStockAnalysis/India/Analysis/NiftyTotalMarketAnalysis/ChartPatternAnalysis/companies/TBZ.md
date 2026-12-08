# TBZ — TRIB BHIMJI ZAVERI LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-10-15 over the pivot ₹698.60 on volume -88.9% vs normal; last close ₹574.45, -17.8% from the pivot.** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/TBZ.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 890). It ranks 890 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +225.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹574.45 | ₹789.00 | ₹110.50 | 27.2% | ₹613.18 | ₹412.23 | 215,721 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹232.50 | 2026-08-12 | ₹232.50 |
| flag top +200% | 2026-09-23 | ₹698.60 |
| flag low −23% | 2026-10-09 | ₹540.75 |
| Pivot | 2026-09-23 | ₹698.60 |
| Breakout | 2026-10-15 | ₹723.00 |
| Last close | 2026-12-07 | ₹574.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 532.2% from ₹110.50 (2026-03-30) to ₹698.60 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 17.2%, 8.6%, 14.2%, 20.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-09) traded 63.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 200.5% from ₹232.50 (2026-08-12) to ₹698.60 (2026-09-23) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 29 sessions (5.8 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 22.6% from the top ₹698.60 to the flag's low ₹540.75 (2026-10-09) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 3.0 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 10.7% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 4 weekly closes lie within 27.6% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-09-23) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -88.9% against the 50-day average on 2026-10-15 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹723.00, +3.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-07-29 | Breakout on 2026-08-26 over the pivot ₹295.70 on volume +73.4% vs normal; last close ₹574.45, +94.3% from the pivot | no | pole weeks |
| Base on top of base | 2026-06-02 | Breakout on 2026-06-16 over the pivot ₹192.02 on volume +125.3% vs normal; last close ₹574.45, +199.2% from the pivot | no | clear uptrend, short advance, second length, market new lows |
| Flat base | 2026-04-16 | Breakout on 2026-05-29 over the pivot ₹157.00 on volume +2205.2% vs normal; last close ₹574.45, +265.9% from the pivot | no | clear uptrend, flat depth, sideways |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
