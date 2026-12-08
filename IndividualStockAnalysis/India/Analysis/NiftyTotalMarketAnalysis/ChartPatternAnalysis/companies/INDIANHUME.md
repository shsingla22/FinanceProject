# INDIANHUME — INDIAN HUME PIPE CO. LTD.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-07 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 102 sessions; pivot ₹432.00 is 47.3% above the last close ₹293.35.** Does not qualify — fails clear uptrend, prior uptrend, short advance, on top.

![weekly chart with the general market](../charts/INDIANHUME.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,201). It ranks 1,201 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -28.8%, Nifty 500 +1.3%, Nifty Microcap 250 +8.9%. The Nifty 500 is in uptrend today.

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹293.35 | ₹432.00 | ₹279.80 | 32.1% | ₹308.72 | ₹340.63 | 44,222 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-22 | ₹327.70 |
| top +29% | 2026-07-13 | ₹421.75 |
| 2nd base low | 2026-11-18 | ₹282.00 |
| Pivot | 2026-07-15 | ₹432.00 |
| Last close | 2026-12-07 | ₹293.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-04): the left peak is 24.9% under the year's high ₹479.00 (2025-07-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-04): up 28.4% from ₹280.00 (2026-03-30) to ₹359.55 (2026-05-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.4%; the stock's usual weekly range 7.3%); ranges 9.0%, 4.6%, 7.5%, 5.3%, 8.7%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-07) traded 6.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-22 over ₹327.05 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +29.0% over that pivot, to ₹421.75 on 2026-07-13 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹282.00 is 13.8% under the first base's pivot ₹327.05 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 102 sessions (20.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-12-12 | Breakout on 2026-07-13 over the pivot ₹369.95 on volume +1629.4% vs normal; last close ₹293.35, -20.7% from the pivot | no | clear uptrend, base length, second bottom |
| Double bottom | 2026-05-04 | Breakout on 2026-06-22 over the pivot ₹327.05 on volume -18.6% vs normal; last close ₹293.35, -10.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume |
| Ascending base | 2025-09-03 | Breakout on 2025-12-24 over the pivot ₹421.35 on volume +70.5% vs normal; last close ₹293.35, -30.4% from the pivot — since fallen below the base's last low | no | clear uptrend, three pullbacks, market pullbacks |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
