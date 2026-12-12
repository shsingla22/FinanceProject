# LUMAXTECH — Lumax Auto Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 22 sessions; pivot ₹2,537.80 is 8.5% above the last close ₹2,339.20 (the same base also meets the flat base rules).** Does not qualify — fails market new lows, rs in base.

![weekly chart with the general market](../charts/LUMAXTECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +50.9%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-01-16 (19.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.55x the average day of the 10 weeks before them — lighter — week by week 0.37x → 0.69x → 0.54x (mixed), while the price went +0.4%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (211,669 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 78,568 | 0.37x | -0.1% |
| 2026-12-04 | 5 | 145,545 | 0.69x | +0.5% |
| 2026-12-08 (in progress) | 2 | 114,558 | 0.54x | -0.0% |
| **The 3 weeks** | 11 | 115,556 | **0.55x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,339.20 | ₹2,537.80 | ₹1,221.20 | 7.8% | ₹2,157.29 | ₹1,888.73 | 194,428 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-28 | ₹2,043.10 |
| top +18% | 2026-11-06 | ₹2,342.50 |
| 2nd base low | 2026-11-11 | ₹2,175.00 |
| Pivot | 2026-11-30 | ₹2,537.80 |
| Last close | 2026-12-08 | ₹2,339.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-23): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-23): up 102.2% from ₹1,083.20 (2025-09-17) to ₹2,190.00 (2026-09-23) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.9%); ranges 17.7%, 14.4%, 8.9%, 5.7%, 9.3%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 142.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-28 over ₹1,985.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.0% over that pivot, to ₹2,342.50 on 2026-11-06 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,175.00 is 9.6% above the first base's pivot ₹1,985.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.2% down from the top, 0.2 months from the start (2026-11-06) to the low (2026-11-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-06 to 2026-12-08 — a square box (4–7 weeks, 7.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -2.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.9% under its 52-week high (2026-11-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +45.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹2,190.00 on volume +181.5% vs normal; last close ₹2,339.20, +6.8% from the pivot (the same base also meets the flat base rules) | no | short advance, three bottoms |
| Double bottom | 2026-09-23 | Breakout on 2026-10-28 over the pivot ₹1,985.00 on volume +232.1% vs normal; last close ₹2,339.20, +17.8% from the pivot | no | vs market, base length, consolidation |
| Double bottom | 2026-06-01 | Breakout on 2026-08-07 over the pivot ₹1,714.00 on volume -3.1% vs normal; last close ₹2,339.20, +36.5% from the pivot | no | vs market, base length, second bottom, breakout volume, rs recovery |
| Double bottom | 2026-04-15 | Breakout on 2026-06-03 over the pivot ₹1,765.50 on volume -29.0% vs normal; last close ₹2,339.20, +32.5% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
