# THANGAMAYL — Thangamayil Jewellery Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-07-27 over the pivot ₹7,165.00 on volume +19.6% vs normal; last close ₹3,654.10, -49.0% from the pivot — since fallen below the base's last low.** Does not qualify — fails breakout volume.

![weekly chart with the general market](../charts/THANGAMAYL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +8.8%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,654.10 | ₹7,430.00 | ₹3,057.00 | 50.8% | ₹4,269.82 | ₹5,033.23 | 79,797 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹3,433.30 | 2026-05-13 | ₹3,433.30 |
| flag top +109% | 2026-07-09 | ₹7,165.00 |
| flag low −14% | 2026-07-17 | ₹6,139.00 |
| Pivot | 2026-07-09 | ₹7,165.00 |
| Breakout | 2026-07-27 | ₹7,309.50 |
| Last close | 2026-12-07 | ₹3,654.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 309.4% from ₹1,750.10 (2025-07-28) to ₹7,165.00 (2026-07-09) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 15.7%, 8.6%, 10.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 78.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-12, 2026-07-03, 2026-07-10); 1 such down week(s) (2026-05-15) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 108.7% from ₹3,433.30 (2026-05-13) to ₹7,165.00 (2026-07-09) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 39 sessions (7.8 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 14.3% from the top ₹7,165.00 to the flag's low ₹6,139.00 (2026-07-17) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 2.4 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 73.5% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 3 weekly closes lie within 7.3% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-09) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +19.6% against the 50-day average on 2026-07-27 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹7,309.50, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-01-08 | Breakout on 2026-04-15 over the pivot ₹4,240.40 on volume +22.0% vs normal; last close ₹3,654.10, -13.8% from the pivot | no | on top, breakout volume |
| Double bottom | 2026-01-08 | Breakout on 2026-04-10 over the pivot ₹4,094.40 on volume -1.6% vs normal; last close ₹3,654.10, -10.8% from the pivot | no | vs market, second bottom, breakout volume |
| Flat base | 2025-11-13 | Breakout on 2026-01-07 over the pivot ₹3,577.90 on volume +286.7% vs normal; last close ₹3,654.10, +2.1% from the pivot | no | flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
