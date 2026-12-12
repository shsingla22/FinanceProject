# BLSE — BLS E-SERVICES LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 89 sessions; pivot ₹169.90 is 4.7% above the last close ₹162.21 (the same base also meets the flat base rules).** Does not qualify — fails rs recovery.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): rs recovery.

![weekly chart with the general market](../charts/BLSE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,024). It ranks 1,024 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +55.3%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-02-06 (2.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹62.15 on 2026-03-09, with the Nifty 500 in a correction, and is +161.0% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.46x → 0.99x (mixed), while the price went +8.7%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (637,389 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 315,138 | 0.49x | +0.5% |
| 2026-12-04 | 5 | 290,777 | 0.46x | -1.6% |
| 2026-12-11 | 5 | 630,338 | 0.99x | +9.9% |
| **The 3 weeks** | 14 | 419,009 | **0.66x** | **+8.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹162.21 | ₹169.90 | ₹62.15 | 4.5% | ₹149.04 | ₹142.91 | 550,086 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹144.16 |
| top +11% | 2026-08-05 | ₹160.00 |
| 2nd base low | 2026-10-23 | ₹136.80 |
| Pivot | 2026-09-22 | ₹169.90 |
| Last close | 2026-12-11 | ₹162.21 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-06): up 130.0% from ₹62.15 (2026-03-09) to ₹142.95 (2026-07-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.7%); ranges 6.3%, 7.8%, 6.6%, 7.3%, 7.1%, 11.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 48.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-07-27 over ₹143.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.2% over that pivot, to ₹160.00 on 2026-08-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹136.80 is 4.9% under the first base's pivot ₹143.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 89 sessions (17.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.5% down from the top, 2.6 months from the start (2026-08-05) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.8 weeks, 2026-08-05 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 92 (first third = 100); +2.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 6 weeks (2026-10-01 → 2026-11-13) and has improved for 4 weeks since; still 9.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +44.1%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-22 | Breakout on 2026-12-09 over the pivot ₹156.00 on volume +53.4% vs normal; last close ₹162.21, +4.0% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery |
| Double bottom | 2026-09-22 | Breakout on 2026-11-27 over the pivot ₹149.89 on volume -13.8% vs normal; last close ₹162.21, +8.2% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, breakout volume, rs in base, rs recovery |
| Flat base | 2026-07-06 | Breakout on 2026-07-27 over the pivot ₹143.85 on volume +112.0% vs normal; last close ₹162.21, +12.8% from the pivot | no | flat length, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
