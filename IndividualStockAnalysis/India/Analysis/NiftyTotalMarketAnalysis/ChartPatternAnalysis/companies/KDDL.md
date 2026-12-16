# KDDL — KDDL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹4,155.50 on volume +176.5% vs normal; last close ₹4,456.00, +7.2% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-08-17, broke out the same day).** Qualifies — every core rule passes.

**§11:** +7.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/KDDL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 839). It ranks 839 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +94.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2016-03-23 (10.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,990.00 on 2026-03-30, with the Nifty 500 in a correction, and is +123.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.77x the average day of the 10 weeks before them — about the same — week by week 0.92x → 0.77x → 0.39x (falling), while the price went -1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (79,339 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 73,005 | 0.92x | +1.9% |
| 2026-12-11 | 5 | 61,402 | 0.77x | -3.8% |
| 2026-12-15 (in progress) | 2 | 30,610 | 0.39x | +0.5% |
| **The 3 weeks** | 12 | 61,105 | **0.77x** | **-1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,456.00 | ₹5,198.00 | ₹1,990.00 | 14.3% | ₹4,207.19 | ₹3,731.49 | 78,924 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹3,463.20 |
| top +11% | 2026-08-04 | ₹3,750.80 |
| 2nd base low | 2026-08-21 | ₹3,510.00 |
| Pivot | 2026-08-05 | ₹4,155.50 |
| Breakout | 2026-09-23 | ₹4,251.90 |
| Last close | 2026-12-15 | ₹4,456.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-24): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-24): up 71.7% from ₹1,990.00 (2026-03-30) to ₹3,416.00 (2026-06-24) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.7%; the stock's usual weekly range 7.9%); ranges 15.4%, 6.3%, 4.4%, 4.9%, 4.8%, 11.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 213.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-21); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-08-03 over ₹3,390.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +10.6% over that pivot, to ₹3,750.80 on 2026-08-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹3,510.00 is 3.5% above the first base's pivot ₹3,390.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 35 sessions (7.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +176.5% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹4,251.90, +2.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.4% down from the top, 0.6 months from the start (2026-08-04) to the low (2026-08-21) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.0 weeks, 2026-08-04 to 2026-09-22 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-07), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 103 (first third = 100); +7.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-22) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-22: the stock +71.5%, the Nifty 500 +4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-18 | Right side of the W forming for 19 sessions; pivot ₹4,895.50 is 9.9% above the last close ₹4,456.00 | no | vs market, base length, consolidation, rs in base |
| Base on top of base | 2026-11-18 | Second base forming for 19 sessions; pivot ₹5,198.00 is 16.7% above the last close ₹4,456.00 (the same base also meets the flat base rules) | no | short advance, second length, market new lows, consolidation, rs in base |
| Base on top of base | 2026-09-23 | Breakout on 2026-11-11 over the pivot ₹4,270.00 on volume +72.3% vs normal; last close ₹4,456.00, +4.4% from the pivot (the same base also meets the flat base rules) | no | on top, consolidation |
| Double bottom | 2026-08-05 | Breakout on 2026-09-23 over the pivot ₹4,128.50 on volume +176.5% vs normal; last close ₹4,456.00, +7.9% from the pivot | no | vs market, base length, consolidation |
| Cup with handle | 2026-08-05 | Breakout on 2026-08-17 over the pivot ₹4,021.80 on volume -33.5% vs normal; last close ₹4,456.00, +10.8% from the pivot | no | vs market, rounded, base length, shakeout, upper half, no wedge, breakout volume, consolidation |
| Cup with handle | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹3,390.00 on volume +7.5% vs normal; last close ₹4,456.00, +31.4% from the pivot | no | depth, vs market, rounded, base length, upper half, breakout volume |
| Double bottom | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹3,390.00 on volume +7.5% vs normal; last close ₹4,456.00, +31.4% from the pivot | no | depth, vs market, base length, breakout volume |
| Flat base | 2026-06-24 | Breakout on 2026-08-03 over the pivot ₹3,416.00 on volume +7.5% vs normal; last close ₹4,456.00, +30.4% from the pivot | no | breakout volume |
| Base on top of base | 2026-05-21 | Breakout on 2026-06-09 over the pivot ₹2,998.80 on volume -21.8% vs normal; last close ₹4,456.00, +48.6% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Flat base | 2026-04-28 | Breakout on 2026-05-20 over the pivot ₹2,594.90 on volume +1031.4% vs normal; last close ₹4,456.00, +71.7% from the pivot | no | clear uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
