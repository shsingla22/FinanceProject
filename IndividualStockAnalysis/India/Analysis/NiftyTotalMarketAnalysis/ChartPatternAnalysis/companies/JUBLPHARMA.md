# JUBLPHARMA — Jubilant Pharmova Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 54 sessions; pivot ₹1,091.85 is 7.5% above the last close ₹1,015.55 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, on top.

![weekly chart with the general market](../charts/JUBLPHARMA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -8.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,015.55 | ₹1,118.50 | ₹786.05 | 9.2% | ₹948.80 | ₹962.47 | 222,501 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-18 | ₹1,065.40 |
| top +4% | 2026-09-18 | ₹1,086.00 |
| 2nd base low | 2026-10-23 | ₹895.10 |
| Pivot | 2026-09-21 | ₹1,091.85 |
| Last close | 2026-12-07 | ₹1,015.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-01-07): the left peak is 11.2% under the year's high ₹1,248.00 (2025-07-30) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-01-07): up 38.1% from ₹802.00 (2025-04-07) to ₹1,107.80 (2026-01-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 3.9%, 6.8%, 9.3%, 3.9%, 3.3%, 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 36.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-18 over ₹1,042.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.2% over that pivot, to ₹1,086.00 on 2026-09-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹895.10 is 14.1% under the first base's pivot ₹1,042.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 54 sessions (10.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-21 | Breakout on 2026-12-07 over the pivot ₹1,001.00 on volume +21.6% vs normal; last close ₹1,015.55, +1.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-09-21 | Breakout on 2026-12-07 over the pivot ₹1,001.00 on volume +21.6% vs normal; last close ₹1,015.55, +1.5% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume |
| Saucer with handle | 2026-01-07 | Breakout on 2026-09-18 over the pivot ₹1,042.00 on volume +7.2% vs normal; last close ₹1,015.55, -2.5% from the pivot | no | clear uptrend, saucer shallow, vs market, handle length, upper half, above 10wk, handle drop, breakout volume |
| Flat base | 2026-05-11 | Breakout on 2026-09-18 over the pivot ₹1,042.00 on volume +7.2% vs normal; last close ₹1,015.55, -2.5% from the pivot | no | clear uptrend, flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
