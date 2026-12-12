# IPCALAB — Ipca Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 100 sessions; pivot ₹2,038.00 is 10.4% above the last close ₹1,845.40.** Does not qualify — fails on top, rs recovery.

![weekly chart with the general market](../charts/IPCALAB.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +29.1%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-02-08 (31.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.57x the average day of the 10 weeks before them — heavier — week by week 0.73x → 2.61x → 0.64x (mixed), while the price went +0.1%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (291,790 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 211,693 | 0.73x | -3.3% |
| 2026-12-04 | 5 | 762,696 | 2.61x | +1.4% |
| 2026-12-08 (in progress) | 2 | 187,780 | 0.64x | +2.0% |
| **The 3 weeks** | 11 | 457,801 | **1.57x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,845.40 | ₹2,038.00 | ₹1,361.70 | 9.4% | ₹1,873.25 | ₹1,815.16 | 321,510 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-30 | ₹1,701.00 |
| top +14% | 2026-07-16 | ₹1,909.90 |
| 2nd base low | 2026-11-27 | ₹1,458.40 |
| Pivot | 2026-09-18 | ₹2,038.00 |
| Last close | 2026-12-08 | ₹1,845.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-20): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-20): up 34.1% from ₹1,251.60 (2025-10-24) to ₹1,678.30 (2026-05-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.3%); ranges 6.2%, 6.5%, 4.0%, 22.5%, 7.4%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 45.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-17, 2026-08-21, 2026-11-08, 2026-12-04); 1 such down week(s) (2026-08-14) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-06-30 over ₹1,670.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +14.4% over that pivot, to ₹1,909.90 on 2026-07-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,458.40 is 12.7% under the first base's pivot ₹1,670.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 100 sessions (20.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.6% down from the top, 4.4 months from the start (2026-07-16) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 20.0 weeks, 2026-07-16 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-08-14); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 111 then 100 (first third = 100); -6.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.3% over 5 weeks (2026-10-23 → 2026-11-27) and has improved for 2 weeks since; still 16.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +11.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-05-20 | Breakout on 2026-06-30 over the pivot ₹1,670.00 on volume +232.3% vs normal; last close ₹1,845.40, +10.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2026-01-09 | Breakout on 2026-06-30 over the pivot ₹1,678.30 on volume +232.3% vs normal; last close ₹1,845.40, +10.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three bottoms |
| Base on top of base | 2025-11-14 | Breakout on 2026-01-09 over the pivot ₹1,550.00 on volume +115.2% vs normal; last close ₹1,845.40, +19.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery |
| Base on top of base | 2025-11-17 | Breakout on 2026-01-08 over the pivot ₹1,521.50 on volume +53.4% vs normal; last close ₹1,845.40, +21.3% from the pivot | no | clear uptrend, market new lows, rs recovery |
| Double bottom | 2025-11-14 | Breakout on 2026-01-07 over the pivot ₹1,487.90 on volume +47.5% vs normal; last close ₹1,845.40, +24.0% from the pivot | no | clear uptrend, depth, vs market, base length, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
