# LT — Larsen & Toubro Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 122 sessions; pivot ₹4,272.30 is 2.7% above the last close ₹4,160.00 (the same base also meets the flat base rules).** Does not qualify — fails on top, rs outperform.

![weekly chart with the general market](../charts/LT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +3.2%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-06-23 (22.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.61x → 0.91x → 0.81x (mixed), while the price went -1.2%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,148,013 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,305,116 | 0.61x | -2.4% |
| 2026-12-04 | 5 | 1,948,085 | 0.91x | +0.1% |
| 2026-12-08 (in progress) | 2 | 1,733,487 | 0.81x | +1.2% |
| **The 3 weeks** | 11 | 1,675,260 | **0.78x** | **-1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,160.00 | ₹4,440.00 | ₹3,288.10 | 6.3% | ₹3,969.12 | ₹3,974.51 | 2,136,094 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-15 | ₹4,169.80 |
| top +2% | 2026-06-15 | ₹4,214.90 |
| 2nd base low | 2026-10-13 | ₹3,592.90 |
| Pivot | 2026-06-25 | ₹4,272.30 |
| Last close | 2026-12-08 | ₹4,160.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-24): up 49.7% from ₹2,965.30 (2025-04-07) to ₹4,440.00 (2026-02-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 6.3%, 3.9%, 2.4%, 3.2%, 2.5%, 2.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 84.4% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-15 over ₹4,149.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.6% over that pivot, to ₹4,214.90 on 2026-06-15 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,592.90 is 13.4% under the first base's pivot ₹4,149.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 122 sessions (24.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 3.9 months from the start (2026-06-15) to the low (2026-10-13) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 24.4 weeks, 2026-06-15 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-07-24, 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); -5.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.5% under its 52-week high (2026-02-20) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-11 | Second base forming for 19 sessions; pivot ₹4,259.00 is 2.4% above the last close ₹4,160.00 | no | prior uptrend, second length, market new lows, consolidation, rs outperform |
| Double bottom | 2026-06-25 | Breakout on 2026-11-09 over the pivot ₹4,125.30 on volume +75.1% vs normal; last close ₹4,160.00, +0.8% from the pivot | no | prior uptrend, vs market, second bottom |
| Base on top of base | 2026-08-25 | Breakout on 2026-11-09 over the pivot ₹4,130.00 on volume +75.1% vs normal; last close ₹4,160.00, +0.7% from the pivot | no | prior uptrend, on top |
| Cup with handle | 2026-06-25 | Breakout on 2026-08-17 over the pivot ₹4,080.00 on volume -45.0% vs normal; last close ₹4,160.00, +2.0% from the pivot | no | prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Cup with handle | 2026-02-24 | Breakout on 2026-06-15 over the pivot ₹4,149.00 on volume +38.7% vs normal; last close ₹4,160.00, +0.3% from the pivot | no | handle length, upper half, breakout volume, heavy selling |
| Flat base | 2026-04-16 | Breakout on 2026-06-15 over the pivot ₹4,149.00 on volume +38.7% vs normal; last close ₹4,160.00, +0.3% from the pivot | no | breakout volume, three bottoms |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-16 over the pivot ₹4,199.00 on volume -40.8% vs normal; last close ₹4,160.00, -0.9% from the pivot (the same base also meets the flat base rules) | no | on top, breakout volume |
| Ascending base | 2025-03-27 | Breakout on 2026-02-16 over the pivot ₹4,195.00 on volume -40.8% vs normal; last close ₹4,160.00, -0.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, breakout volume |
| Base on top of base | 2025-11-27 | Breakout on 2026-01-01 over the pivot ₹4,140.00 on volume -7.6% vs normal; last close ₹4,160.00, +0.5% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
