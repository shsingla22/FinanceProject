# CRAFTSMAN — Craftsman Automation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 61 sessions; pivot ₹12,625.00 is 0.5% above the last close ₹12,559.00 (the same base also meets the flat base rules).** Qualifies — every core rule passes.

![weekly chart with the general market](../charts/CRAFTSMAN.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +80.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-03-25 (5.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹6,451.50 on 2026-03-23, with the Nifty 500 in a correction, and is +94.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.89x the average day of the 10 weeks before them — about the same — week by week 1.16x → 0.84x → 0.50x (falling), while the price went +7.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (59,045 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 68,336 | 1.16x | +2.4% |
| 2026-12-04 | 5 | 49,548 | 0.84x | +1.3% |
| 2026-12-08 (in progress) | 2 | 29,528 | 0.50x | +3.2% |
| **The 3 weeks** | 11 | 52,740 | **0.89x** | **+7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,559.00 | ₹12,625.00 | ₹6,451.50 | 0.5% | ₹11,200.50 | ₹10,373.57 | 54,967 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-30 | ₹10,047.00 |
| top +20% | 2026-09-09 | ₹11,999.00 |
| 2nd base low | 2026-10-08 | ₹9,980.00 |
| Pivot | 2026-12-08 | ₹12,625.00 |
| Last close | 2026-12-08 | ₹12,559.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-19): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-19): up 94.9% from ₹5,100.00 (2025-06-23) to ₹9,938.00 (2026-06-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 7.9%, 7.4%, 10.4%, 6.5%, 4.7%, 4.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 56.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-31, 2026-09-04); 1 such down week(s) (2026-10-30) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-30 over ₹10,037.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.5% over that pivot, to ₹11,999.00 on 2026-09-09 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹9,980.00 is 0.6% under the first base's pivot ₹10,037.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 61 sessions (12.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.8% down from the top, 1.0 months from the start (2026-09-09) to the low (2026-10-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 12.2 weeks, 2026-09-09 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 104 (first third = 100); +1.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +39.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Breakout on 2026-11-19 over the pivot ₹11,400.00 on volume +86.2% vs normal; last close ₹12,559.00, +10.2% from the pivot | no | market new lows |
| Double bottom | 2026-09-09 | Breakout on 2026-10-19 over the pivot ₹11,005.00 on volume -2.7% vs normal; last close ₹12,559.00, +14.1% from the pivot | no | vs market, base length, second bottom, breakout volume, consolidation |
| Base on top of base | 2026-06-19 | Breakout on 2026-07-30 over the pivot ₹10,037.00 on volume +97.9% vs normal; last close ₹12,559.00, +25.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-05-08 | Breakout on 2026-06-19 over the pivot ₹9,738.00 on volume +94.8% vs normal; last close ₹12,559.00, +29.0% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows, consolidation |
| Cup with handle | 2026-05-08 | Breakout on 2026-06-15 over the pivot ₹9,300.00 on volume -9.1% vs normal; last close ₹12,559.00, +35.0% from the pivot | no | vs market, rounded, base length, upper half, breakout volume, consolidation |
| Cup with handle | 2026-02-03 | Breakout on 2026-05-07 over the pivot ₹7,933.00 on volume +4342.6% vs normal; last close ₹12,559.00, +58.3% from the pivot | no | no wedge |
| Double bottom | 2026-01-06 | Breakout on 2026-05-07 over the pivot ₹8,220.00 on volume +4342.6% vs normal; last close ₹12,559.00, +52.8% from the pivot | no | handle length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-01-02 | Breakout on 2026-05-07 over the pivot ₹8,220.00 on volume +4342.6% vs normal; last close ₹12,559.00, +52.8% from the pivot | no | on top |
| Double bottom | 2025-11-11 | Breakout on 2025-12-26 over the pivot ₹7,179.50 on volume +227.1% vs normal; last close ₹12,559.00, +74.9% from the pivot | no | depth, vs market, base length, second bottom |
| Base on top of base | 2025-11-11 | Breakout on 2025-12-26 over the pivot ₹7,378.50 on volume +227.1% vs normal; last close ₹12,559.00, +70.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
