# PAISALO — PAISALO DIGITAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 53 sessions; pivot ₹94.88 is 30.6% above the last close ₹72.63.** Does not qualify — fails short advance.

![weekly chart with the general market](../charts/PAISALO.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 643). Its size segment is the Nifty Microcap 250. Over the last year: the stock +87.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹72.63 | ₹94.88 | ₹30.00 | 23.4% | ₹76.17 | ₹71.62 | 7,602,194 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-07 | ₹79.41 |
| top +27% | 2026-09-21 | ₹94.88 |
| 2nd base low | 2026-10-26 | ₹67.69 |
| Pivot | 2026-09-21 | ₹94.88 |
| Last close | 2026-12-07 | ₹72.63 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-17): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-17): up 159.2% from ₹29.86 (2025-08-26) to ₹77.39 (2026-07-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.9%); ranges 6.9%, 4.1%, 7.6%, 6.7%, 5.9%, 1.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 22.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-09-07 over ₹74.99 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +26.5% over that pivot, to ₹94.88 on 2026-09-21 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹67.69 is 9.7% under the first base's pivot ₹74.99 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 53 sessions (10.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-17 | Breakout on 2026-09-07 over the pivot ₹74.99 on volume +111.1% vs normal; last close ₹72.63, -3.1% from the pivot | no | vs market, base length |
| Base on top of base | 2026-07-02 | Breakout on 2026-09-07 over the pivot ₹77.39 on volume +111.1% vs normal; last close ₹72.63, -6.2% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows |
| Base on top of base | 2026-06-08 | Breakout on 2026-07-01 over the pivot ₹61.00 on volume +722.4% vs normal; last close ₹72.63, +19.1% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows |
| Flat base | 2026-04-30 | Breakout on 2026-05-29 over the pivot ₹51.45 on volume +119.3% vs normal; last close ₹72.63, +41.2% from the pivot | no | flat length |
| Double bottom | 2025-09-18 | Breakout on 2026-04-10 over the pivot ₹39.29 on volume +202.9% vs normal; last close ₹72.63, +84.9% from the pivot | no | clear uptrend, vs market, base length, second bottom |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
