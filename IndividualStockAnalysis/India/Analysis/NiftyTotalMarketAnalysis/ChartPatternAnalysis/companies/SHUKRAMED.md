# SHUKRAMED — SHUKRA MEDTECH LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Flag forming for 5 sessions; pivot ₹107.33 is 11.7% above the last close ₹96.12.** Does not qualify — fails flag depth, flag volume.

![weekly chart with the general market](../charts/SHUKRAMED.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,098). It ranks 1,098 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +132.1%, Nifty 500 +2.7%, Nifty Microcap 250 -3.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹96.12 | ₹107.33 | ₹40.06 | 10.4% | ₹79.47 | — | 11,414,077 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹50.03 | 2026-10-23 | ₹50.03 |
| flag top +115% | 2026-12-01 | ₹107.33 |
| flag low −28% | 2026-12-03 | ₹77.10 |
| Pivot | 2026-12-01 | ₹107.33 |
| Last close | 2026-12-07 | ₹96.12 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 167.9% from ₹40.06 (2026-08-14) to ₹107.33 (2026-12-01) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 2 (range ≤ 6.0%; the stock's usual weekly range 9.9%); ranges 35.4%, 11.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 159.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 114.5% from ₹50.03 (2026-10-23) to ₹107.33 (2026-12-01) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 26 sessions (5.2 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 28.2% from the top ₹107.33 to the flag's low ₹77.10 (2026-12-03) | ❌ **fail** |
| Flag | … usually in 3, 4, 5 weeks. | 1.0 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 297.2% of the pole's | ❌ **fail** |
| Flag | Tight closes at the flag. | the flag's 2 weekly closes lie within 12.5% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in uptrend when the pole topped (2026-12-01) | ✅ pass |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
