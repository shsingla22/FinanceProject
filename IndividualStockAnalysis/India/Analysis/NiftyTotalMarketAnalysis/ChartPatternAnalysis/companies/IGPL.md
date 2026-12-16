# IGPL — I G PETROCHEMICALS LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 67 sessions; pivot ₹617.70 is 22.4% above the last close ₹504.80 (the same base also meets the flat base rules).** Does not qualify — fails three bottoms, rs in base, rs recovery.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): three bottoms, rs in base, rs recovery.

![weekly chart with the general market](../charts/IGPL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,212). It ranks 1,212 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +29.6%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-01-29 (19.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.37x the average day of the 10 weeks before them — lighter — week by week 0.42x → 0.29x → 0.44x (mixed), while the price went -2.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (79,700 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 33,703 | 0.42x | +2.0% |
| 2026-12-11 | 5 | 22,928 | 0.29x | -1.7% |
| 2026-12-15 (in progress) | 2 | 34,888 | 0.44x | -2.5% |
| **The 3 weeks** | 12 | 29,411 | **0.37x** | **-2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹504.80 | ₹617.70 | ₹315.00 | 18.3% | ₹534.97 | ₹504.65 | 61,400 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-01 | ₹548.35 |
| top +8% | 2026-09-08 | ₹590.00 |
| 2nd base low | 2026-12-15 | ₹491.50 |
| Pivot | 2026-11-05 | ₹617.70 |
| Last close | 2026-12-15 | ₹504.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 69.0% from ₹315.00 (2026-03-09) to ₹532.45 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 6.5%, 10.7%, 5.5%, 6.5%, 8.5%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 21.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-04, 2026-09-25, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-01 over ₹544.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +8.3% over that pivot, to ₹590.00 on 2026-09-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹491.50 is 9.8% under the first base's pivot ₹544.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 67 sessions (13.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.7% down from the top, 3.2 months from the start (2026-09-08) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.4 weeks, 2026-09-08 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 3 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 85 (first third = 100); -12.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 20.5% over 12 weeks (2026-09-25 → 2026-12-15) and has improved for 0 weeks since; still 20.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +15.7%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-05 | Breakout on 2026-09-01 over the pivot ₹544.90 on volume +66.7% vs normal; last close ₹504.80, -7.4% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Flat base | 2026-05-19 | Breakout on 2026-08-03 over the pivot ₹483.30 on volume +562.3% vs normal; last close ₹504.80, +4.4% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-05-19 | Breakout on 2026-07-27 over the pivot ₹467.85 on volume +313.8% vs normal; last close ₹504.80, +7.9% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery |
| Double bottom | 2026-05-19 | Breakout on 2026-07-27 over the pivot ₹467.85 on volume +313.8% vs normal; last close ₹504.80, +7.9% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery |
| Cup with handle | 2026-06-18 | Breakout on 2026-07-23 over the pivot ₹443.75 on volume +168.2% vs normal; last close ₹504.80, +13.8% from the pivot | no | depth, vs market, rounded, base length, upper half, above 10wk, rs in base, rs recovery |
| Double bottom | 2026-06-18 | Breakout on 2026-07-23 over the pivot ₹443.75 on volume +168.2% vs normal; last close ₹504.80, +13.8% from the pivot | no | depth, vs market, base length, second bottom, upper half, above 10wk, rs in base, rs recovery |
| Base on top of base | 2026-03-18 | Breakout on 2026-04-09 over the pivot ₹390.00 on volume +233.8% vs normal; last close ₹504.80, +29.4% from the pivot | no | clear uptrend, prior uptrend, on top, second length, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-12-12 | Breakout on 2026-03-18 over the pivot ₹375.00 on volume +289.6% vs normal; last close ₹504.80, +34.6% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Ascending base | 2026-02-11 | Breakout on 2026-03-18 over the pivot ₹375.00 on volume +289.6% vs normal; last close ₹504.80, +34.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, higher lows, market pullbacks, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
