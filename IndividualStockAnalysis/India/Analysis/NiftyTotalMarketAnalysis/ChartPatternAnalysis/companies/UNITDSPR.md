# UNITDSPR — United Spirits Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹1,520.10 is 2.8% above the last close ₹1,478.90.** Does not qualify — fails prior uptrend, second length, market new lows, consolidation, rs in base.

![weekly chart with the general market](../charts/UNITDSPR.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +2.6%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2001-09-27 (25.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.76x the average day of the 10 weeks before them — about the same — week by week 0.71x → 0.82x → 0.73x (mixed), while the price went +0.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,022,017 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 726,797 | 0.71x | +0.7% |
| 2026-12-04 | 5 | 836,488 | 0.82x | -0.6% |
| 2026-12-08 (in progress) | 2 | 741,460 | 0.73x | +0.7% |
| **The 3 weeks** | 11 | 779,323 | **0.76x** | **+0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,478.90 | ₹1,563.40 | ₹1,210.80 | 5.4% | ₹1,405.00 | ₹1,402.52 | 1,052,514 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹1,460.00 |
| top +4% | 2026-11-25 | ₹1,520.10 |
| 2nd base low | 2026-12-02 | ₹1,438.50 |
| Pivot | 2026-11-25 | ₹1,520.10 |
| Last close | 2026-12-08 | ₹1,478.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-21): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-21): up 29.1% from ₹1,210.80 (2026-04-07) to ₹1,563.40 (2026-08-21) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 4.2%, 3.8%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 51.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹1,455.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.5% over that pivot, to ₹1,520.10 on 2026-11-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,438.50 is 1.1% under the first base's pivot ₹1,455.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.4% down from the top, 0.2 months from the start (2026-11-25) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-25 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -1.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.9% under its 52-week high (2026-08-21) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +19.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-21 | Breakout on 2026-11-19 over the pivot ₹1,455.00 on volume +46.2% vs normal; last close ₹1,478.90, +1.6% from the pivot | no | prior uptrend, rounded, shakeout, no wedge, rs in base |
| Base on top of base | 2026-11-04 | Breakout on 2026-11-19 over the pivot ₹1,455.00 on volume +46.2% vs normal; last close ₹1,478.90, +1.6% from the pivot | no | prior uptrend, second length, market new lows, consolidation |
| Double bottom | 2026-08-21 | Breakout on 2026-11-04 over the pivot ₹1,404.50 on volume -46.4% vs normal; last close ₹1,478.90, +5.3% from the pivot | no | prior uptrend, base length, second bottom, upper half, above 10wk, handle drop, breakout volume, rs in base |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-24 over the pivot ₹1,441.00 on volume +314.4% vs normal; last close ₹1,478.90, +2.6% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation |
| Cup with handle | 2026-02-18 | Breakout on 2026-07-06 over the pivot ₹1,414.40 on volume +47.1% vs normal; last close ₹1,478.90, +4.6% from the pivot | no | clear uptrend, prior uptrend, rounded, handle length, upper half, above 10wk, no wedge, handle drop, rs outperform |
| Base on top of base | 2026-04-22 | Breakout on 2026-07-06 over the pivot ₹1,414.40 on volume +47.1% vs normal; last close ₹1,478.90, +4.6% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs outperform |
| Double bottom | 2026-04-27 | Breakout on 2026-06-18 over the pivot ₹1,342.10 on volume +151.3% vs normal; last close ₹1,478.90, +10.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs outperform |
| Double bottom | 2026-02-18 | Breakout on 2026-04-21 over the pivot ₹1,345.40 on volume +102.2% vs normal; last close ₹1,478.90, +9.9% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
