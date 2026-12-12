# ADANIPORTS — Adani Ports and Special Economic Zone Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 21 sessions; pivot ₹1,979.00 is 3.8% above the last close ₹1,907.10 (the same base also meets the flat base rules).** Does not qualify — fails market new lows, rs outperform.

![weekly chart with the general market](../charts/ADANIPORTS.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +25.6%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-11-27 (19.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.28x the average day of the 10 weeks before them — heavier — week by week 1.27x → 1.54x → 0.67x (mixed), while the price went -0.5%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,882,395 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,658,850 | 1.27x | -1.9% |
| 2026-12-04 | 5 | 4,432,110 | 1.54x | +2.0% |
| 2026-12-08 (in progress) | 2 | 1,920,620 | 0.67x | -0.5% |
| **The 3 weeks** | 11 | 3,694,290 | **1.28x** | **-0.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,907.10 | ₹1,979.00 | ₹1,292.00 | 3.6% | ₹1,853.82 | ₹1,800.84 | 3,239,622 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹1,872.00 |
| top +8% | 2026-11-08 | ₹1,962.00 |
| 2nd base low | 2026-12-01 | ₹1,845.60 |
| Pivot | 2026-11-11 | ₹1,979.00 |
| Last close | 2026-12-08 | ₹1,907.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-03): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-03): up 46.5% from ₹1,290.50 (2025-08-14) to ₹1,891.10 (2026-07-03) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.1%); ranges 7.2%, 4.5%, 2.8%, 4.0%, 4.8%, 2.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 136.2% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹1,824.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.6% over that pivot, to ₹1,962.00 on 2026-11-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,845.60 is 1.2% above the first base's pivot ₹1,824.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.9% down from the top, 0.8 months from the start (2026-11-08) to the low (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-08 to 2026-12-08 — a square box (4–7 weeks, 5.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -5.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.1% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +5.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-03 | Breakout on 2026-11-04 over the pivot ₹1,891.10 on volume +45.5% vs normal; last close ₹1,907.10, +0.8% from the pivot | no | flat depth |
| Cup with handle | 2026-07-03 | Breakout on 2026-10-29 over the pivot ₹1,824.00 on volume +187.7% vs normal; last close ₹1,907.10, +4.6% from the pivot | no | vs market, rounded, upper half, above 10wk |
| Base on top of base | 2026-05-27 | Breakout on 2026-07-02 over the pivot ₹1,881.70 on volume -18.8% vs normal; last close ₹1,907.10, +1.3% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Flat base | 2026-02-09 | Breakout on 2026-04-27 over the pivot ₹1,618.80 on volume +32.7% vs normal; last close ₹1,907.10, +17.8% from the pivot | no | flat depth, breakout volume |
| Base on top of base | 2025-11-12 | Breakout on 2026-02-04 over the pivot ₹1,549.00 on volume +222.9% vs normal; last close ₹1,907.10, +23.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
