# VIJAYA — Vijaya Diagnostic Centre Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 81 sessions; pivot ₹1,659.70 is 1.2% above the last close ₹1,639.50 (the same base also meets the base on top of base and flat base rules).** Does not qualify — fails three bottoms.

It passes the pattern's own rules and the general rules, and fails only the rules of the document's sections 9–11 (wide and loose structures, faulty patterns, relative strength): three bottoms.

![weekly chart with the general market](../charts/VIJAYA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +62.2%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-09-14 (5.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹848.00 on 2026-03-30, with the Nifty 500 in a correction, and is +93.3% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.44x the average day of the 10 weeks before them — heavier — week by week 2.94x → 0.59x → 0.56x (falling), while the price went +4.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (172,089 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 505,340 | 2.94x | -1.3% |
| 2026-12-04 | 5 | 102,167 | 0.59x | +5.2% |
| 2026-12-08 (in progress) | 2 | 96,186 | 0.56x | +0.4% |
| **The 3 weeks** | 11 | 247,688 | **1.44x** | **+4.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,639.50 | ₹1,659.70 | ₹848.00 | 1.2% | ₹1,492.69 | ₹1,429.53 | 188,135 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-12 | ₹1,510.60 |
| top +6% | 2026-08-12 | ₹1,525.00 |
| 2nd base low | 2026-10-22 | ₹1,335.00 |
| Pivot | 2026-12-07 | ₹1,659.70 |
| Last close | 2026-12-08 | ₹1,639.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-15): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-15): up 62.7% from ₹848.00 (2026-03-30) to ₹1,379.30 (2026-05-15) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.4%, 6.8%, 12.2%, 7.8%, 6.5%, 2.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 51.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-14, 2026-11-20); 1 such down week(s) (2026-11-27) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-12 over ₹1,441.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +5.8% over that pivot, to ₹1,525.00 on 2026-08-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,335.00 is 7.4% under the first base's pivot ₹1,441.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 81 sessions (16.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.5% down from the top, 2.3 months from the start (2026-08-12) to the low (2026-10-22) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 16.2 weeks, 2026-08-12 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-27); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 4 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14, 2026-09-18, 2026-10-16, 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ❌ **fail** |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-01 ₹1,399.20 and 2026-11-05 ₹1,412.40, head 2026-10-22 ₹1,335.00 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 100 (first third = 100); +8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.1% under its 52-week high (2026-09-18) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +25.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Breakout on 2026-11-18 over the pivot ₹1,505.00 on volume +265.2% vs normal; last close ₹1,639.50, +8.9% from the pivot | no | vs market, base length, second bottom, shakeout, upper half, above 10wk, rs in base |
| Base on top of base | 2026-05-11 | Breakout on 2026-08-12 over the pivot ₹1,441.80 on volume +429.4% vs normal; last close ₹1,639.50, +13.7% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Base on top of base | 2026-07-02 | Breakout on 2026-07-16 over the pivot ₹1,410.00 on volume +35.5% vs normal; last close ₹1,639.50, +16.3% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-06-05 | Breakout on 2026-07-02 over the pivot ₹1,390.00 on volume +3.0% vs normal; last close ₹1,639.50, +17.9% from the pivot | no | depth, vs market, base length, second bottom, breakout volume, consolidation |
| Ascending base | 2026-02-17 | Breakout on 2026-07-02 over the pivot ₹1,380.00 on volume +3.0% vs normal; last close ₹1,639.50, +18.8% from the pivot | no | clear uptrend, three pullbacks, higher lows, market pullbacks, breakout volume |
| Double bottom | 2025-04-22 | Breakout on 2026-05-05 over the pivot ₹1,164.70 on volume -30.9% vs normal; last close ₹1,639.50, +40.8% from the pivot | no | base length, second bottom, breakout volume |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-24 over the pivot ₹1,051.25 on volume +270.4% vs normal; last close ₹1,639.50, +56.0% from the pivot | no | clear uptrend, rounded, base length, shakeout, no wedge, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-24 over the pivot ₹1,051.25 on volume +270.4% vs normal; last close ₹1,639.50, +56.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, rs recovery |
| Double bottom | 2026-01-01 | Breakout on 2026-02-09 over the pivot ₹990.00 on volume -79.9% vs normal; last close ₹1,639.50, +65.6% from the pivot | no | clear uptrend, base length, second bottom, shakeout, upper half, above 10wk, no wedge, breakout volume, rs in base, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
