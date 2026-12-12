# JSWENERGY — JSW Energy Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 23 sessions; pivot ₹529.95 is 7.9% above the last close ₹491.25 (the same base also meets the flat base rules).** Does not qualify — fails market new lows, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/JSWENERGY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +1.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-01-04 (16.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 1.02x → 1.13x → 0.75x (mixed), while the price went -4.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,407,032 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 2,458,164 | 1.02x | -5.5% |
| 2026-12-04 | 5 | 2,726,065 | 1.13x | +0.6% |
| 2026-12-08 (in progress) | 2 | 1,812,891 | 0.75x | +0.7% |
| **The 3 weeks** | 11 | 2,462,615 | **1.02x** | **-4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹491.25 | ₹617.35 | ₹427.75 | 20.4% | ₹491.00 | ₹529.44 | 2,490,957 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹523.35 |
| top +2% | 2026-11-05 | ₹525.00 |
| 2nd base low | 2026-11-30 | ₹478.20 |
| Pivot | 2026-11-08 | ₹529.95 |
| Last close | 2026-12-08 | ₹491.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-11): the left peak is 5.5% under the year's high ₹617.35 (2026-05-29); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-11): up 36.4% from ₹427.75 (2026-01-27) to ₹583.40 (2026-08-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 6.3%, 3.2%, 3.7%, 7.9%, 6.3%, 1.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 41.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-05 over ₹516.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.6% over that pivot, to ₹525.00 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹478.20 is 7.4% under the first base's pivot ₹516.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 23 sessions (4.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.9% down from the top, 0.8 months from the start (2026-11-05) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 8.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 92 (first third = 100); -9.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 23.0% over 28 weeks (2026-05-29 → 2026-12-08) and has improved for 0 weeks since; still 23.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -14.0%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-11 | Breakout on 2026-11-05 over the pivot ₹516.60 on volume -13.8% vs normal; last close ₹491.25, -4.9% from the pivot — since fallen below the base's last low | no | vs market, rounded, shakeout, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-29 | Breakout on 2026-08-10 over the pivot ₹572.85 on volume -25.4% vs normal; last close ₹491.25, -14.2% from the pivot — since fallen below the base's last low | no | vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Base on top of base | 2026-04-28 | Breakout on 2026-05-27 over the pivot ₹585.65 on volume +155.9% vs normal; last close ₹491.25, -16.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Base on top of base | 2026-03-12 | Breakout on 2026-04-16 over the pivot ₹534.80 on volume +72.7% vs normal; last close ₹491.25, -8.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs in base |
| Double bottom | 2026-03-13 | Breakout on 2026-04-15 over the pivot ₹523.25 on volume +99.8% vs normal; last close ₹491.25, -6.1% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, consolidation, rs in base, rs outperform |
| Cup with handle | 2026-01-05 | Breakout on 2026-03-12 over the pivot ₹506.25 on volume +634.3% vs normal; last close ₹491.25, -3.0% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2025-10-07 | Breakout on 2026-03-12 over the pivot ₹506.25 on volume +634.3% vs normal; last close ₹491.25, -3.0% from the pivot | no | clear uptrend, vs market, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
