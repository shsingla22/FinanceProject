# CENTUM — CENTUM ELECTRONICS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 58 sessions; pivot ₹4,999.50 is 9.6% above the last close ₹4,561.30.** Does not qualify — fails short advance, rs in base, rs recovery.

![weekly chart with the general market](../charts/CENTUM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 700). Its size segment is the Nifty Microcap 250. Over the last year: the stock +103.4%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-10-05 (19.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.64x the average day of the 10 weeks before them — heavier — week by week 0.57x → 5.12x → 1.63x (mixed), while the price went +14.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (95,180 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 54,346 | 0.57x | +4.8% |
| 2026-12-11 | 5 | 487,619 | 5.12x | +3.1% |
| 2026-12-15 (in progress) | 2 | 155,099 | 1.63x | +5.7% |
| **The 3 weeks** | 12 | 251,668 | **2.64x** | **+14.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,561.30 | ₹4,999.50 | ₹2,044.20 | 8.8% | ₹4,195.84 | ₹3,928.49 | 119,204 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-07 | ₹4,376.90 |
| top +23% | 2026-09-22 | ₹4,894.80 |
| 2nd base low | 2026-10-23 | ₹3,670.40 |
| Pivot | 2026-09-23 | ₹4,999.50 |
| Last close | 2026-12-15 | ₹4,561.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-30): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-30): up 91.6% from ₹2,044.20 (2026-01-12) to ₹3,916.00 (2026-06-30) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.9%; the stock's usual weekly range 9.8%); ranges 8.7%, 6.2%, 14.8%, 7.8%, 20.8%, 6.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 41.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-11, 2026-09-25, 2026-12-11); 1 such down week(s) (2026-10-01) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-07 over ₹3,968.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +23.3% over that pivot, to ₹4,894.80 on 2026-09-22 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,670.40 is 7.5% under the first base's pivot ₹3,968.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.0% down from the top, 1.0 months from the start (2026-09-22) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-09-22 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-16, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 91 (first third = 100); -11.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.5% over 8 weeks (2026-10-01 → 2026-11-27) and has improved for 3 weeks since; still 12.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +25.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-07 | Breakout on 2026-09-07 over the pivot ₹3,968.80 on volume +1568.6% vs normal; last close ₹4,561.30, +14.9% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows, consolidation |
| Double bottom | 2026-06-30 | Breakout on 2026-08-07 over the pivot ₹3,809.00 on volume -50.4% vs normal; last close ₹4,561.30, +19.8% from the pivot | no | vs market, base length, breakout volume |
| Base on top of base | 2026-05-29 | Breakout on 2026-06-30 over the pivot ₹3,749.80 on volume +14.4% vs normal; last close ₹4,561.30, +21.6% from the pivot | no | market new lows, breakout volume |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-21 over the pivot ₹3,198.80 on volume +409.9% vs normal; last close ₹4,561.30, +42.6% from the pivot (the same base also meets the flat base rules) | no | on top, market new lows |
| Flat base | 2026-03-20 | Breakout on 2026-04-17 over the pivot ₹3,070.00 on volume +160.2% vs normal; last close ₹4,561.30, +48.6% from the pivot | no | flat length, consolidation |
| Base on top of base | 2026-02-24 | Breakout on 2026-03-20 over the pivot ₹2,965.00 on volume +246.9% vs normal; last close ₹4,561.30, +53.8% from the pivot | no | clear uptrend, second length, consolidation |
| Flat base | 2025-12-22 | Breakout on 2026-02-20 over the pivot ₹2,511.10 on volume +3303.4% vs normal; last close ₹4,561.30, +81.6% from the pivot | no | clear uptrend, flat depth, rs recovery, rs outperform |
| Cup with handle | 2026-01-12 | Breakout on 2026-02-10 over the pivot ₹2,460.00 on volume -18.9% vs normal; last close ₹4,561.30, +85.4% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-11-18 | Breakout on 2025-12-26 over the pivot ₹2,431.90 on volume -23.2% vs normal; last close ₹4,561.30, +87.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
