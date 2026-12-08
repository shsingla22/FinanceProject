# ORIENTHOT — ORIENT HOTELS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹185.03 is 3.4% above the last close ₹178.94.** Does not qualify — fails clear uptrend, short advance, second length, market new lows.

![weekly chart with the general market](../charts/ORIENTHOT.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,090). It ranks 1,090 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +54.9%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹178.94 | ₹185.03 | ₹80.00 | 3.3% | ₹166.95 | ₹141.17 | 719,549 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-16 | ₹151.80 |
| top +22% | 2026-11-17 | ₹181.80 |
| 2nd base low | 2026-11-18 | ₹172.20 |
| Pivot | 2026-12-01 | ₹185.03 |
| Last close | 2026-12-07 | ₹178.94 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-24): the left peak is 13.7% under the year's high ₹168.99 (2025-07-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-24): up 82.3% from ₹80.00 (2026-03-16) to ₹145.88 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 5.3%, 5.8%, 5.8%, 1.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 90.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-16 over ₹148.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.2% over that pivot, to ₹181.80 on 2026-11-17 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹172.20 is 15.7% above the first base's pivot ₹148.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-24 | Breakout on 2026-10-16 over the pivot ₹148.80 on volume +94.0% vs normal; last close ₹178.94, +20.3% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-08-19 | Breakout on 2026-10-16 over the pivot ₹147.67 on volume +94.0% vs normal; last close ₹178.94, +21.2% from the pivot | no | clear uptrend |
| Double bottom | 2026-07-20 | Breakout on 2026-08-19 over the pivot ₹139.49 on volume +3234.2% vs normal; last close ₹178.94, +28.3% from the pivot | no | clear uptrend, vs market, base length, second bottom |
| Cup with handle | 2026-02-10 | Breakout on 2026-06-15 over the pivot ₹110.64 on volume +513.6% vs normal; last close ₹178.94, +61.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, no wedge, handle drop |
| Base on top of base | 2026-05-06 | Breakout on 2026-06-15 over the pivot ₹110.64 on volume +513.6% vs normal; last close ₹178.94, +61.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Double bottom | 2026-05-07 | Breakout on 2026-06-08 over the pivot ₹103.00 on volume +185.8% vs normal; last close ₹178.94, +73.7% from the pivot | no | clear uptrend, vs market, base length |
| Flat base | 2026-04-10 | Breakout on 2026-05-06 over the pivot ₹104.80 on volume +110.8% vs normal; last close ₹178.94, +70.7% from the pivot | no | clear uptrend, prior uptrend, flat length |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
