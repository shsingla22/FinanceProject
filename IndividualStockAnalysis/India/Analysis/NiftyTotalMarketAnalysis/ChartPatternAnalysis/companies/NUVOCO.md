# NUVOCO — Nuvoco Vistas Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 15 sessions; pivot ₹375.25 is 3.5% above the last close ₹362.65 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation.

![weekly chart with the general market](../charts/NUVOCO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +3.3%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-08-23 (5.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹276.25 on 2026-03-24, with the Nifty 500 in a correction, and is +31.3% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.47x the average day of the 10 weeks before them — lighter — week by week 0.82x → 0.39x → 0.26x (falling), while the price went +1.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (507,113 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 413,966 | 0.82x | +0.4% |
| 2026-12-04 | 5 | 197,205 | 0.39x | +0.4% |
| 2026-12-11 | 5 | 133,318 | 0.26x | +0.4% |
| **The 3 weeks** | 14 | 236,320 | **0.47x** | **+1.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹362.65 | ₹398.00 | ₹276.25 | 8.9% | ₹343.54 | ₹334.61 | 472,962 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-20 | ₹358.50 |
| top +6% | 2026-11-20 | ₹375.25 |
| 2nd base low | 2026-12-04 | ₹345.60 |
| Pivot | 2026-11-20 | ₹375.25 |
| Last close | 2026-12-11 | ₹362.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-04): the left peak is 25.7% under the year's high ₹477.50 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-04): up 28.4% from ₹276.25 (2026-03-24) to ₹354.80 (2026-09-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 10.7%, 5.0%, 7.1%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 18.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-20 over ₹353.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.2% over that pivot, to ₹375.25 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹345.60 is 2.2% under the first base's pivot ₹353.50 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.9% down from the top, 0.5 months from the start (2026-11-20) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-20 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); +0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.7% under its 52-week high (2025-12-26), back from a 16.4% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +20.4%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-09-04 | Breakout on 2026-11-20 over the pivot ₹353.50 on volume +3067.0% vs normal; last close ₹362.65, +2.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-07-15 | Breakout on 2026-11-20 over the pivot ₹353.50 on volume +3067.0% vs normal; last close ₹362.65, +2.6% from the pivot (another base of the same kind, from 2026-09-04, broke out the same day) | no | clear uptrend, vs market, upper half, above 10wk, no wedge |
| Ascending base | 2026-09-04 | Breakout on 2026-11-20 over the pivot ₹354.80 on volume +3067.0% vs normal; last close ₹362.65, +2.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, three bottoms |
| Base on top of base | 2026-05-29 | Breakout on 2026-07-15 over the pivot ₹365.75 on volume +5352.2% vs normal; last close ₹362.65, -0.8% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, consolidation, rs recovery, rs outperform |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-29 over the pivot ₹340.00 on volume +910.5% vs normal; last close ₹362.65, +6.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-05-07 over the pivot ₹318.00 on volume +871.4% vs normal; last close ₹362.65, +14.0% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk, heavy selling, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-15 | Breakout on 2026-05-07 over the pivot ₹318.00 on volume +871.4% vs normal; last close ₹362.65, +14.0% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |
| Double bottom | 2025-12-26 | Breakout on 2026-02-11 over the pivot ₹354.20 on volume +6.6% vs normal; last close ₹362.65, +2.4% from the pivot | no | clear uptrend, depth, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
