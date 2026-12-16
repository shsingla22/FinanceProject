# ULTRACEMCO — UltraTech Cement Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 17 sessions; pivot ₹12,988.00 is 7.2% above the last close ₹12,113.00 (the same base also meets the ascending base and flat base rules).** Does not qualify — fails second length, market new lows, consolidation, rs outperform.

![weekly chart with the general market](../charts/ULTRACEMCO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +6.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-08-24 (22.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.95x the average day of the 10 weeks before them — about the same — week by week 1.08x → 0.85x → 0.89x (mixed), while the price went -3.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (292,587 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 315,072 | 1.08x | -5.6% |
| 2026-12-11 | 5 | 249,151 | 0.85x | +2.8% |
| 2026-12-15 (in progress) | 2 | 259,290 | 0.89x | -0.7% |
| **The 3 weeks** | 12 | 278,308 | **0.95x** | **-3.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,113.00 | ₹13,110.00 | ₹10,325.00 | 7.6% | ₹11,930.00 | ₹11,580.73 | 281,892 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-06 | ₹12,450.00 |
| top +5% | 2026-11-20 | ₹12,939.00 |
| 2nd base low | 2026-12-07 | ₹11,856.00 |
| Pivot | 2026-11-23 | ₹12,988.00 |
| Last close | 2026-12-15 | ₹12,113.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-02-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-02-10): up 30.5% from ₹10,047.85 (2025-02-28) to ₹13,110.00 (2026-02-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 6.4%, 4.1%, 8.2%, 3.7%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 45.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-06 over ₹12,282.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.3% over that pivot, to ₹12,939.00 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹11,856.00 is 3.5% under the first base's pivot ₹12,282.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 17 sessions (3.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.4% down from the top, 0.6 months from the start (2026-11-20) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-20 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -6.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.0% under its 52-week high (2026-02-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +5.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-05 | Breakout on 2026-11-20 over the pivot ₹12,600.00 on volume +73.8% vs normal; last close ₹12,113.00, -3.9% from the pivot | no | clear uptrend, prior uptrend, rounded, no wedge |
| Double bottom | 2026-02-10 | Breakout on 2026-11-06 over the pivot ₹12,282.00 on volume +62.1% vs normal; last close ₹12,113.00, -1.4% from the pivot | no | base length, heavy selling, rs in base |
| Base on top of base | 2026-07-21 | Breakout on 2026-08-05 over the pivot ₹12,172.00 on volume -36.1% vs normal; last close ₹12,113.00, -0.5% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs outperform |
| Double bottom | 2026-04-28 | Breakout on 2026-07-15 over the pivot ₹11,751.00 on volume +17.5% vs normal; last close ₹12,113.00, +3.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, breakout volume, rs outperform |
| Cup with handle | 2026-04-28 | Breakout on 2026-07-03 over the pivot ₹11,674.00 on volume -56.3% vs normal; last close ₹12,113.00, +3.8% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base |
| Base on top of base | 2026-01-27 | Breakout on 2026-02-09 over the pivot ₹12,952.00 on volume -7.4% vs normal; last close ₹12,113.00, -6.5% from the pivot — since fallen below the base's last low | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2025-09-04 | Breakout on 2026-01-14 over the pivot ₹12,250.00 on volume +89.6% vs normal; last close ₹12,113.00, -1.1% from the pivot | no | vs market, upper half, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
