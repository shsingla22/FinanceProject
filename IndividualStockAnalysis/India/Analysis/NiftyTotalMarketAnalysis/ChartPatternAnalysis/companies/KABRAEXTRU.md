# KABRAEXTRU — KABRA EXTRUSION TECHNIK L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**High tight flag: Flag forming for 48 sessions; pivot ₹888.70 is 10.7% above the last close ₹802.50.** Does not qualify — fails pole weeks, flag depth.

![weekly chart with the general market](../charts/KABRAEXTRU.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,020). It ranks 1,020 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +243.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹802.50 | ₹888.70 | ₹180.00 | 9.7% | ₹748.72 | ₹542.90 | 101,031 |

## The pattern: High tight flag

| Point | Date | Price |
|---|---|---:|
| pole start ₹345.65 | 2026-07-24 | ₹345.65 |
| flag top +157% | 2026-09-28 | ₹888.70 |
| flag low −27% | 2026-10-26 | ₹645.20 |
| Pivot | 2026-09-28 | ₹888.70 |
| Last close | 2026-12-07 | ₹802.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 393.7% from ₹180.00 (2026-01-20) to ₹888.70 (2026-09-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.7%; the stock's usual weekly range 11.2%); ranges 17.0%, 10.2%, 8.3%, 8.1%, 15.0%, 3.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 37.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-08-07, 2026-08-14, 2026-09-11); 0 such down week(s) | ✅ pass |
| Pole · core | The stock moves 100%–120% in a very short period: the pole. | up 157.1% from ₹345.65 (2026-07-24) to ₹888.70 (2026-09-28) | ✅ pass |
| Pole · core | … in 4–8 weeks. | 45 sessions (9.0 weeks) | ❌ **fail** |
| Flag · core | It then corrects sideways no more than 10%–25%: the flag. | 27.4% from the top ₹888.70 to the flag's low ₹645.20 (2026-10-26) | ❌ **fail** |
| Flag | … usually in 3, 4, 5 weeks. | 9.6 weeks | ❌ **fail** |
| Flag · core | Volume subsides at the flag. | the flag's average daily volume is 15.6% of the pole's | ✅ pass |
| Flag | Tight closes at the flag. | the flag's 11 weekly closes lie within 19.8% of one another | ❌ **fail** |
| Market | It occurs in few stocks during a bull market. | the Nifty 500 was in correction when the pole topped (2026-09-28) | ❌ **fail** |
| Pivot and breakout · core | Volume suddenly rises at the buy point (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-08-28 | Breakout on 2026-07-06 over the pivot ₹284.50 on volume +1087.1% vs normal; last close ₹802.50, +182.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom |
| Flat base | 2026-04-22 | Breakout on 2026-06-30 over the pivot ₹267.00 on volume +309.4% vs normal; last close ₹802.50, +200.6% from the pivot | no | clear uptrend, flat depth |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
