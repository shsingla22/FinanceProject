# BLACKBUCK — Blackbuck Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 80 sessions; pivot ₹659.70 is 29.2% above the last close ₹510.50.** Does not qualify — fails clear uptrend, on top, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BLACKBUCK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -18.5%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-22 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 0.81x → 1.25x → 1.10x (mixed), while the price went -0.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (502,379 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 406,210 | 0.81x | -2.8% |
| 2026-12-11 | 5 | 626,022 | 1.25x | +2.8% |
| 2026-12-15 (in progress) | 2 | 554,313 | 1.10x | -0.9% |
| **The 3 weeks** | 12 | 522,482 | **1.04x** | **-0.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹510.50 | ₹707.40 | ₹495.05 | 27.8% | ₹536.10 | ₹562.20 | 449,221 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-07 | ₹577.65 |
| top +10% | 2026-08-20 | ₹635.00 |
| 2nd base low | 2026-12-08 | ₹495.05 |
| Pivot | 2026-09-22 | ₹659.70 |
| Last close | 2026-12-15 | ₹510.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-13): the left peak is 20.3% under the year's high ₹748.00 (2025-10-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-13): up 39.2% from ₹428.25 (2025-07-03) to ₹596.25 (2026-07-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.1%; the stock's usual weekly range 8.4%); ranges 6.7%, 10.0%, 2.7%, 5.3%, 7.1%, 6.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 38.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-21, 2026-09-11, 2026-09-18, 2026-12-11); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-07 over ₹575.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.4% over that pivot, to ₹635.00 on 2026-08-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹495.05 is 13.9% under the first base's pivot ₹575.00 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 80 sessions (16.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 22.0% down from the top, 3.6 months from the start (2026-08-20) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.0 weeks, 2026-08-20 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 82 (first third = 100); -21.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.2% over 48 weeks (2026-01-02 → 2026-12-04) and has improved for 2 weeks since; still 27.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -6.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-06-19 | Breakout on 2026-08-19 over the pivot ₹596.25 on volume +737.9% vs normal; last close ₹510.50, -14.4% from the pivot — since fallen below the base's last low | no | clear uptrend, rs recovery, rs outperform |
| Cup with handle | 2026-07-13 | Breakout on 2026-08-07 over the pivot ₹575.00 on volume -8.5% vs normal; last close ₹510.50, -11.2% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
