# MUFIN — MUFIN GREEN FINANCE LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 84 sessions; pivot ₹145.00 is 13.9% above the last close ₹127.31 (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails three bottoms, rs recovery, rs outperform.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): three bottoms, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MUFIN.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,074). It ranks 1,074 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +18.6%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-06 (3.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.27x the average day of the 10 weeks before them — heavier — week by week 0.65x → 1.65x → 1.59x (mixed), while the price went -7.0%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,182,042 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 766,098 | 0.65x | -2.6% |
| 2026-12-04 | 5 | 1,950,653 | 1.65x | -2.9% |
| 2026-12-08 (in progress) | 2 | 1,878,623 | 1.59x | -1.7% |
| **The 3 weeks** | 11 | 1,506,809 | **1.27x** | **-7.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹127.31 | ₹145.00 | ₹95.00 | 12.2% | ₹133.81 | ₹131.90 | 1,320,207 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-05 | ₹134.45 |
| top +4% | 2026-08-07 | ₹138.40 |
| 2nd base low | 2026-12-08 | ₹123.22 |
| Pivot | 2026-11-05 | ₹145.00 |
| Last close | 2026-12-08 | ₹127.31 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-02): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-02): up 97.1% from ₹70.00 (2025-06-24) to ₹138.00 (2026-07-02) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.3%; the stock's usual weekly range 7.2%); ranges 8.9%, 4.6%, 3.5%, 4.2%, 9.8%, 6.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 66.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 2 such down week(s) (2026-10-23, 2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-05 over ₹133.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.7% over that pivot, to ₹138.40 on 2026-08-07 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹123.22 is 7.7% under the first base's pivot ₹133.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 84 sessions (16.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.0% down from the top, 4.0 months from the start (2026-08-07) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.8 weeks, 2026-08-07 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-30, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 103 then 96 (first third = 100); -9.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.6% over 8 weeks (2026-10-16 → 2026-12-08) and has improved for 0 weeks since; still 15.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +7.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-21 | Breakout on 2026-10-13 over the pivot ₹136.23 on volume +59.0% vs normal; last close ₹127.31, -6.5% from the pivot | no | depth, base length, second bottom |
| Double bottom | 2026-07-02 | Breakout on 2026-08-05 over the pivot ₹133.50 on volume +33.8% vs normal; last close ₹127.31, -4.6% from the pivot | no | depth, vs market, base length, breakout volume |
| Base on top of base | 2026-05-26 | Breakout on 2026-06-17 over the pivot ₹128.18 on volume +27.4% vs normal; last close ₹127.31, -0.7% from the pivot (the same base also meets the ascending base rules) | no | second length, market new lows, breakout volume, consolidation, rs in base |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-20 over the pivot ₹121.00 on volume +21.2% vs normal; last close ₹127.31, +5.2% from the pivot | no | shakeout, no wedge, breakout volume |
| Double bottom | 2025-11-04 | Breakout on 2026-05-20 over the pivot ₹121.00 on volume +21.2% vs normal; last close ₹127.31, +5.2% from the pivot | no | clear uptrend, base length, second bottom, shakeout, no wedge, breakout volume |
| Flat base | 2026-04-20 | Breakout on 2026-05-20 over the pivot ₹121.00 on volume +21.2% vs normal; last close ₹127.31, +5.2% from the pivot | no | flat length, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
