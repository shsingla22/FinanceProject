# PNBHOUSING — PNB Housing Finance Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 38 sessions; pivot ₹1,226.30 is 6.7% above the last close ₹1,148.90 (the same base also meets the flat base rules).** Does not qualify — fails on top, market new lows.

![weekly chart with the general market](../charts/PNBHOUSING.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +26.4%, Nifty 500 +1.3%, Nifty Smallcap 250 +8.1%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,148.90 | ₹1,226.30 | ₹729.60 | 6.3% | ₹1,136.20 | ₹1,105.73 | 880,388 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-12 | ₹1,200.00 |
| top +2% | 2026-10-13 | ₹1,224.80 |
| 2nd base low | 2026-11-03 | ₹1,052.70 |
| Pivot | 2026-11-25 | ₹1,226.30 |
| Last close | 2026-12-07 | ₹1,148.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 66.0% from ₹729.60 (2026-03-09) to ₹1,211.50 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.4%, 5.5%, 7.7%, 6.2%, 6.1%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 47.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-10-30) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-12 over ₹1,195.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.5% over that pivot, to ₹1,224.80 on 2026-10-13 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,052.70 is 11.9% under the first base's pivot ₹1,195.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 38 sessions (7.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-13 | Breakout on 2026-10-13 over the pivot ₹1,211.50 on volume -7.3% vs normal; last close ₹1,148.90, -5.2% from the pivot (the same base also meets the ascending base and flat base rules) | no | breakout volume |
| Double bottom | 2026-08-26 | Breakout on 2026-10-12 over the pivot ₹1,195.00 on volume +69.5% vs normal; last close ₹1,148.90, -3.9% from the pivot | no | base length, second bottom |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-07 over the pivot ₹1,105.00 on volume +117.0% vs normal; last close ₹1,148.90, +4.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance, market new lows |
| Double bottom | 2025-06-09 | Breakout on 2026-04-24 over the pivot ₹1,015.75 on volume +116.8% vs normal; last close ₹1,148.90, +13.1% from the pivot | no | vs market, base length |
| Flat base | 2026-02-09 | Breakout on 2026-04-08 over the pivot ₹872.00 on volume -11.2% vs normal; last close ₹1,148.90, +31.8% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, breakout volume |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-24 over the pivot ₹952.00 on volume +168.9% vs normal; last close ₹1,148.90, +20.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2025-10-29 | Breakout on 2025-12-24 over the pivot ₹952.75 on volume +168.9% vs normal; last close ₹1,148.90, +20.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2025-11-03 | Breakout on 2025-12-12 over the pivot ₹921.00 on volume +276.6% vs normal; last close ₹1,148.90, +24.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
