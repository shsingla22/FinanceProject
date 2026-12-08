# LMW — LMW LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 77 sessions; pivot ₹20,151.00 is 13.2% above the last close ₹17,808.00.** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/LMW.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 389). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +18.1%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹17,808.00 | ₹20,151.00 | ₹11,920.00 | 11.6% | ₹16,905.00 | ₹16,841.10 | 6,449 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-13 | ₹18,747.00 |
| top +13% | 2026-08-17 | ₹20,151.00 |
| 2nd base low | 2026-10-23 | ₹15,317.00 |
| Pivot | 2026-08-17 | ₹20,151.00 |
| Last close | 2026-12-07 | ₹17,808.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is 0.6% under the year's high ₹17,063.00 (2025-07-15); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 42.3% from ₹11,920.00 (2026-03-30) to ₹16,957.00 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.4%; the stock's usual weekly range 5.6%); ranges 10.8%, 5.5%, 4.6%, 5.9%, 7.8%, 2.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 38.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-08-21, 2026-12-04); 1 such down week(s) (2026-10-23) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-13 over ₹17,800.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +13.2% over that pivot, to ₹20,151.00 on 2026-08-17 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹15,317.00 is 13.9% under the first base's pivot ₹17,800.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 77 sessions (15.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-11-12 | Breakout on 2026-12-04 over the pivot ₹18,025.00 on volume +4.1% vs normal; last close ₹17,808.00, -1.2% from the pivot | no | clear uptrend, flat length, breakout volume |
| Flat base | 2026-06-19 | Breakout on 2026-08-13 over the pivot ₹17,800.00 on volume +636.1% vs normal; last close ₹17,808.00, +0.0% from the pivot | no | clear uptrend |
| Ascending base | 2026-02-10 | Breakout on 2026-08-13 over the pivot ₹17,699.00 on volume +636.1% vs normal; last close ₹17,808.00, +0.6% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-17 over the pivot ₹16,198.00 on volume +303.4% vs normal; last close ₹17,808.00, +9.9% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-26 over the pivot ₹15,246.00 on volume +22.9% vs normal; last close ₹17,808.00, +16.8% from the pivot | no | clear uptrend, prior uptrend, rounded, breakout volume |
| Double bottom | 2025-11-06 | Breakout on 2026-02-04 over the pivot ₹15,500.00 on volume +63.5% vs normal; last close ₹17,808.00, +14.9% from the pivot | no | clear uptrend, prior uptrend, depth, vs market |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
