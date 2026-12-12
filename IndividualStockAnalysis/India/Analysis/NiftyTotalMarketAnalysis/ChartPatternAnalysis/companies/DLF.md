# DLF — DLF Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹816.00 is 2.2% above the last close ₹798.80.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation, rs in base.

![weekly chart with the general market](../charts/DLF.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +11.0%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-07-05 (19.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 1.05x → 0.76x → 0.67x (falling), while the price went +1.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,385,369 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,565,218 | 1.05x | +2.6% |
| 2026-12-04 | 5 | 2,586,192 | 0.76x | -0.8% |
| 2026-12-11 | 5 | 2,283,249 | 0.67x | -0.0% |
| **The 3 weeks** | 14 | 2,757,720 | **0.81x** | **+1.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹798.80 | ₹816.00 | ₹489.40 | 2.1% | ₹736.51 | ₹675.47 | 3,130,502 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-29 | ₹694.35 |
| top +18% | 2026-11-26 | ₹812.35 |
| 2nd base low | 2026-12-04 | ₹770.30 |
| Pivot | 2026-11-30 | ₹816.00 |
| Last close | 2026-12-11 | ₹798.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-10): the left peak is 19.2% under the year's high ₹856.45 (2025-07-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-10): up 41.4% from ₹489.40 (2026-04-02) to ₹692.00 (2026-07-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 4.2%, 5.7%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 88.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-29 over ₹685.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.4% over that pivot, to ₹812.35 on 2026-11-26 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹770.30 is 12.3% above the first base's pivot ₹685.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.2% down from the top, 0.3 months from the start (2026-11-26) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-26 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 98 (first third = 100); -2.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.0% under its 52-week high (2026-11-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +41.9%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹685.85 on volume -4.5% vs normal; last close ₹798.80, +16.5% from the pivot | no | clear uptrend, depth, rounded, upper half, above 10wk, breakout volume |
| Double bottom | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹685.85 on volume -4.5% vs normal; last close ₹798.80, +16.5% from the pivot | no | clear uptrend, depth, upper half, above 10wk, breakout volume |
| Base on top of base | 2026-07-10 | Breakout on 2026-10-29 over the pivot ₹692.00 on volume -4.5% vs normal; last close ₹798.80, +15.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume |
| Base on top of base | 2026-05-07 | Breakout on 2026-06-16 over the pivot ₹620.30 on volume +33.8% vs normal; last close ₹798.80, +28.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform |
| Ascending base | 2026-03-18 | Breakout on 2026-06-16 over the pivot ₹620.00 on volume +33.8% vs normal; last close ₹798.80, +28.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹607.90 on volume +157.3% vs normal; last close ₹798.80, +31.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹607.90 on volume +157.3% vs normal; last close ₹798.80, +31.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-07 over the pivot ₹614.80 on volume -28.2% vs normal; last close ₹798.80, +29.9% from the pivot | no | clear uptrend, prior uptrend, upper half, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
