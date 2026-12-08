# SETL — STANDARD ENGNG TCNLGY LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Breakout on 2026-08-17 over the pivot ₹307.00 on volume +54.2% vs normal; last close ₹411.05, +33.9% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend.

![weekly chart with the general market](../charts/SETL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 648). Its size segment is the Nifty Microcap 250. Over the last year: the stock +160.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹411.05 | ₹468.15 | ₹104.56 | 12.2% | ₹373.46 | ₹315.20 | 677,373 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹127.51 | 2026-05-18 | ₹127.51 |
| flag top +139% | 2026-07-03 | ₹305.30 |
| flag low −16% | 2026-07-08 | ₹255.00 |
| Pivot | 2026-08-12 | ₹307.00 |
| Breakout | 2026-08-17 | ₹308.70 |
| Last close | 2026-12-07 | ₹411.05 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 192.0% from ₹104.56 (2026-03-30) to ₹305.30 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 12.3%, 12.2%, 8.8%, 9.7%, 6.9%, 11.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-31) traded 40.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-05, 2026-06-19, 2026-06-25, 2026-07-03); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 139.4% from ₹127.51 (2026-05-18) to ₹305.30 (2026-07-03) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 32 sessions (6.4 weeks) | ✅ pass |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 16.5% from the top ₹305.30 to the flag's low ₹255.00 (2026-07-08) | ✅ pass |
| Flag | … usually in 3, 4, 5 weeks. | 6.2 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 59.0% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 7 weekly closes lie within 9.4% of one another | ✅ pass |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in a mixed phase when the pole topped (2026-07-03) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | +54.2% against the 50-day average on 2026-08-17 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹308.70, +0.6% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-03 | Breakout on 2026-08-12 over the pivot ₹298.00 on volume +50.1% vs normal; last close ₹411.05, +37.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, handle drop |
| Double bottom | 2026-07-03 | Breakout on 2026-08-12 over the pivot ₹298.00 on volume +50.1% vs normal; last close ₹411.05, +37.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Cup with handle | 2026-02-10 | Breakout on 2026-06-05 over the pivot ₹145.00 on volume +1196.0% vs normal; last close ₹411.05, +183.5% from the pivot (another base of the same kind, from 2026-05-08, broke out the same day) | no | clear uptrend, prior uptrend, rounded, shakeout, above 10wk |
| Flat base | 2026-04-08 | Breakout on 2026-06-05 over the pivot ₹145.00 on volume +1196.0% vs normal; last close ₹411.05, +183.5% from the pivot | no | clear uptrend |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
