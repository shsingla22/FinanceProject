# SIGMAADV — SIGMA ADVANCED SYSTEM LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-01 over the pivot ₹979.90 on volume -34.6% vs normal; last close ₹1,057.25, +7.9% from the pivot.** Does not qualify — fails clear uptrend, flat length, flat depth, breakout volume.

![weekly chart with the general market](../charts/SIGMAADV.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 415). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +426.5%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,057.25 | ₹1,165.00 | ₹140.10 | 9.2% | ₹938.74 | ₹745.42 | 327,660 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹979.90 | 2026-11-05 | ₹979.90 |
| low −19% | 2026-11-16 | ₹790.85 |
| Pivot | 2026-11-05 | ₹979.90 |
| Breakout | 2026-12-01 | ₹1,023.60 |
| Last close | 2026-12-07 | ₹1,057.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.9% under the year's high ₹1,165.00 (2026-10-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 599.4% from ₹140.10 (2026-03-16) to ₹979.90 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 8.5%; the stock's usual weekly range 14.1%); ranges 13.5%, 14.1%, 19.7%, 7.8%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 78.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 19.3% from the base's high ₹979.90 to its low ₹790.85 (2026-11-16) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -34.6% against the 50-day average on 2026-12-01 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,023.60, +4.5% over the pivot, in the upper half of the day's range | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| High tight flag | 2026-06-25 | Breakout on 2026-08-03 over the pivot ₹638.10 on volume -58.6% vs normal; last close ₹1,057.25, +65.7% from the pivot | no | pole weeks, flag depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
