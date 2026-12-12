# TVSMOTOR — TVS Motor Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 19 sessions; pivot ₹4,636.10 is 5.9% above the last close ₹4,377.60 (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation, rs in base.

![weekly chart with the general market](../charts/TVSMOTOR.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +19.3%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-08-02 (26.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.02x the average day of the 10 weeks before them — about the same — week by week 0.78x → 1.29x → 0.82x (mixed), while the price went -4.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (808,304 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 631,688 | 0.78x | -1.4% |
| 2026-12-04 | 5 | 1,044,892 | 1.29x | -3.3% |
| 2026-12-08 (in progress) | 2 | 663,584 | 0.82x | +0.1% |
| **The 3 weeks** | 11 | 825,307 | **1.02x** | **-4.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,377.60 | ₹4,636.10 | ₹3,228.00 | 5.6% | ₹4,298.10 | ₹4,018.84 | 818,824 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-28 | ₹4,239.90 |
| top +12% | 2026-11-11 | ₹4,636.10 |
| 2nd base low | 2026-12-01 | ₹4,302.00 |
| Pivot | 2026-11-11 | ₹4,636.10 |
| Last close | 2026-12-08 | ₹4,377.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 39.7% from ₹3,209.80 (2025-08-19) to ₹4,484.50 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 5.0%, 5.8%, 2.9%, 7.1%, 2.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 36.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-28 over ₹4,138.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.0% over that pivot, to ₹4,636.10 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,302.00 is 4.0% above the first base's pivot ₹4,138.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.2% down from the top, 0.7 months from the start (2026-11-11) to the low (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -4.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.9% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +32.0%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-10 | Breakout on 2026-11-06 over the pivot ₹4,490.00 on volume -32.9% vs normal; last close ₹4,377.60, -2.5% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Cup with handle | 2026-08-26 | Breakout on 2026-10-28 over the pivot ₹4,138.00 on volume +75.8% vs normal; last close ₹4,377.60, +5.8% from the pivot | no | rounded, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-02-26 | Breakout on 2026-07-28 over the pivot ₹3,974.70 on volume +59.5% vs normal; last close ₹4,377.60, +10.1% from the pivot | no | flat depth |
| Double bottom | 2026-04-10 | Breakout on 2026-07-21 over the pivot ₹3,775.00 on volume +107.1% vs normal; last close ₹4,377.60, +16.0% from the pivot (another base of the same kind, from 2026-02-26, broke out the same day) | no | vs market, second bottom, rs outperform |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-25 over the pivot ₹3,909.00 on volume +1.4% vs normal; last close ₹4,377.60, +12.0% from the pivot (the same base also meets the ascending base and flat base rules) (another base of the same kind, from 2026-02-11, broke out the same day) | no | breakout volume |
| Cup with handle | 2026-01-05 | Breakout on 2026-02-11 over the pivot ₹3,820.00 on volume +67.2% vs normal; last close ₹4,377.60, +14.6% from the pivot | no | depth, rounded, base length, upper half, above 10wk, no wedge |
| Base on top of base | 2025-10-17 | Breakout on 2026-01-01 over the pivot ₹3,734.90 on volume -20.0% vs normal; last close ₹4,377.60, +17.2% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Cup with handle | 2025-10-23 | Breakout on 2025-12-22 over the pivot ₹3,687.20 on volume -24.8% vs normal; last close ₹4,377.60, +18.7% from the pivot | no | depth, vs market, base length, shakeout, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
