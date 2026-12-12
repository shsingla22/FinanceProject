# ADVENZYMES — Advanced Enzyme Tech Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 16 sessions; pivot ₹299.70 is 2.9% above the last close ₹291.30 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ADVENZYMES.png)

**The market around it.** It ranks 986 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -4.8%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-08-01 (10.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.59x the average day of the 10 weeks before them — lighter — week by week 0.54x → 0.46x → 0.76x (mixed), while the price went +0.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (242,541 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 131,704 | 0.54x | -1.7% |
| 2026-12-04 | 5 | 112,761 | 0.46x | +0.6% |
| 2026-12-11 | 5 | 184,457 | 0.76x | +1.4% |
| **The 3 weeks** | 14 | 143,779 | **0.59x** | **+0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹291.30 | ₹419.00 | ₹246.80 | 30.5% | ₹276.86 | ₹307.82 | 216,984 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-19 | ₹296.25 |
| top +4% | 2026-11-19 | ₹299.70 |
| 2nd base low | 2026-12-07 | ₹271.00 |
| Pivot | 2026-11-19 | ₹299.70 |
| Last close | 2026-12-11 | ₹291.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-10): the left peak is 25.8% under the year's high ₹419.00 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-10): up 23.4% from ₹251.95 (2026-03-30) to ₹311.00 (2026-09-10) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 8.2%, 6.4%, 4.1%, 8.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 61.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-19 over ₹288.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.1% over that pivot, to ₹299.70 on 2026-11-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹271.00 is 5.9% under the first base's pivot ₹288.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.6% down from the top, 0.6 months from the start (2026-11-19) to the low (2026-12-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-19 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); -0.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.0% over 22 weeks (2026-05-22 → 2026-10-23) and has improved for 7 weeks since; still 27.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -19.4%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-10 | Breakout on 2026-11-19 over the pivot ₹288.00 on volume +190.3% vs normal; last close ₹291.30, +1.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-11-13 | Breakout on 2026-04-27 over the pivot ₹312.90 on volume +792.2% vs normal; last close ₹291.30, -6.9% from the pivot — since fallen below the base's last low | no | clear uptrend, upper half, rs recovery, rs outperform |
| Double bottom | 2026-01-07 | Breakout on 2026-02-11 over the pivot ₹303.85 on volume +460.6% vs normal; last close ₹291.30, -4.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
