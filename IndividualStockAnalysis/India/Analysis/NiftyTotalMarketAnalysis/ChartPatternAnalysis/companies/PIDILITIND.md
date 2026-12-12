# PIDILITIND — Pidilite Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹1,630.00 is 3.7% above the last close ₹1,571.50.** Does not qualify — fails second length, market new lows, consolidation, rs outperform.

![weekly chart with the general market](../charts/PIDILITIND.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +7.0%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-03-29 (31.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.17x the average day of the 10 weeks before them — about the same — week by week 1.07x → 1.21x → 1.26x (rising), while the price went -3.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (836,476 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 892,336 | 1.07x | -1.6% |
| 2026-12-04 | 5 | 1,010,805 | 1.21x | -2.4% |
| 2026-12-08 (in progress) | 2 | 1,057,739 | 1.26x | +1.0% |
| **The 3 weeks** | 11 | 976,259 | **1.17x** | **-3.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,571.50 | ₹1,707.50 | ₹1,259.00 | 8.0% | ₹1,538.07 | ₹1,561.90 | 896,898 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹1,620.00 |
| top +1% | 2026-11-20 | ₹1,620.00 |
| 2nd base low | 2026-12-07 | ₹1,533.00 |
| Pivot | 2026-11-23 | ₹1,630.00 |
| Last close | 2026-12-08 | ₹1,571.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-14): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-14): up 35.6% from ₹1,259.00 (2026-04-06) to ₹1,707.50 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 6.4%, 4.0%, 3.8%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 54.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹1,609.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +0.7% over that pivot, to ₹1,620.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,533.00 is 4.7% under the first base's pivot ₹1,609.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.4% down from the top, 0.6 months from the start (2026-11-20) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-20 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 97 (first third = 100); -3.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.8% under its 52-week high (2026-08-14) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.7%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-14 | Breakout on 2026-11-20 over the pivot ₹1,609.00 on volume +42.5% vs normal; last close ₹1,571.50, -2.3% from the pivot | no | rounded, upper half, rs in base |
| Double bottom | 2026-08-14 | Breakout on 2026-11-20 over the pivot ₹1,609.00 on volume +42.5% vs normal; last close ₹1,571.50, -2.3% from the pivot | no | second bottom, upper half, rs in base |
| Flat base | 2026-07-07 | Breakout on 2026-08-03 over the pivot ₹1,637.90 on volume -28.0% vs normal; last close ₹1,571.50, -4.1% from the pivot | no | prior uptrend, flat length, breakout volume, consolidation |
| Base on top of base | 2026-04-22 | Breakout on 2026-05-07 over the pivot ₹1,426.00 on volume +62.7% vs normal; last close ₹1,571.50, +10.2% from the pivot | no | prior uptrend, second length, market new lows, consolidation, rs outperform |
| Cup with handle | 2025-11-24 | Breakout on 2026-04-21 over the pivot ₹1,400.40 on volume -17.6% vs normal; last close ₹1,571.50, +12.2% from the pivot | no | prior uptrend, rounded, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Cup with handle | 2025-09-03 | Breakout on 2026-02-26 over the pivot ₹1,506.00 on volume +15.6% vs normal; last close ₹1,571.50, +4.3% from the pivot | no | prior uptrend, depth, rounded, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |
| Double bottom | 2025-09-03 | Breakout on 2026-02-26 over the pivot ₹1,506.00 on volume +15.6% vs normal; last close ₹1,571.50, +4.3% from the pivot | no | prior uptrend, depth, shakeout, upper half, above 10wk, no wedge, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
