# YASHO — YASHO INDUSTRIES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-07-22 over the pivot ₹3,180.30 on volume -47.8% vs normal; last close ₹3,584.60, +12.7% from the pivot.** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/YASHO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 825). It ranks 825 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +122.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,584.60 | ₹4,994.00 | ₹1,130.00 | 28.2% | ₹3,562.96 | ₹3,482.27 | 42,395 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹1,431.40 | 2026-04-30 | ₹1,431.40 |
| flag top +122% | 2026-07-02 | ₹3,180.30 |
| flag low −14% | 2026-07-07 | ₹2,745.00 |
| Pivot | 2026-07-02 | ₹3,180.30 |
| Breakout | 2026-07-22 | ₹3,218.20 |
| Last close | 2026-12-07 | ₹3,584.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 181.4% from ₹1,130.00 (2026-01-09) to ₹3,180.30 (2026-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 12.2%, 10.9%, 6.8%, 10.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-10) traded 97.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-05-22, 2026-05-29, 2026-06-05, 2026-06-12); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 122.2% from ₹1,431.40 (2026-04-30) to ₹3,180.30 (2026-07-02) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 42 sessions (8.4 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 13.7% from the top ₹3,180.30 to the flag's low ₹2,745.00 (2026-07-07) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.8 weeks | ✅ pass |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 40.9% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 4 weekly closes lie within 3.3% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-02) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | -47.8% against the 50-day average on 2026-07-22 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,218.20, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-11-13 | Breakout on 2026-05-19 over the pivot ₹1,759.00 on volume +1284.8% vs normal; last close ₹3,584.60, +103.8% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, shakeout, no wedge |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-11 over the pivot ₹1,625.00 on volume +251.1% vs normal; last close ₹3,584.60, +120.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows |
| Double bottom | 2026-02-27 | Breakout on 2026-04-17 over the pivot ₹1,527.80 on volume -46.4% vs normal; last close ₹3,584.60, +134.6% from the pivot | no | clear uptrend, base length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
