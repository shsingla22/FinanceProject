# SHAILY — Shaily Engineering Plastics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 85 sessions; pivot ₹3,615.20 is 2.5% above the last close ₹3,525.80.** Does not qualify — fails short advance.

![weekly chart with the general market](../charts/SHAILY.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +41.3%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-04-04 (4.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹1,770.90 on 2026-04-15, with the Nifty 500 in a correction, and is +99.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.33x the average day of the 10 weeks before them — heavier — week by week 6.02x → 0.78x → 0.92x (mixed), while the price went +13.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (132,541 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 797,275 | 6.02x | +7.4% |
| 2026-12-04 | 5 | 103,075 | 0.78x | +2.7% |
| 2026-12-11 | 5 | 121,990 | 0.92x | +2.4% |
| **The 3 weeks** | 14 | 308,173 | **2.33x** | **+13.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,525.80 | ₹3,615.20 | ₹1,770.90 | 2.5% | ₹3,195.26 | ₹3,092.14 | 166,459 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-24 | ₹2,969.70 |
| top +22% | 2026-08-11 | ₹3,615.20 |
| 2nd base low | 2026-10-23 | ₹2,712.10 |
| Pivot | 2026-08-11 | ₹3,615.20 |
| Last close | 2026-12-11 | ₹3,525.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-10): up 110.6% from ₹1,535.90 (2025-08-08) to ₹3,233.90 (2026-06-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.8%; the stock's usual weekly range 9.7%); ranges 10.0%, 4.3%, 5.1%, 18.9%, 5.6%, 6.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 84.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-09-25) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-07-24 over ₹2,956.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +22.3% over that pivot, to ₹3,615.20 on 2026-08-11 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,712.10 is 8.3% under the first base's pivot ₹2,956.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 85 sessions (17.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.0% down from the top, 2.4 months from the start (2026-08-11) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 17.0 weeks, 2026-08-11 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | a head-and-shoulders bottom: shoulders 2026-10-01 ₹2,972.80 and 2026-11-06 ₹2,890.10, head 2026-10-23 ₹2,712.10 | ❌ **fail** |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); +2.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +20.0%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-26 | Breakout on 2026-12-10 over the pivot ₹3,525.00 on volume +67.4% vs normal; last close ₹3,525.80, +0.0% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-10-30 | Breakout on 2026-11-26 over the pivot ₹3,199.70 on volume +1662.8% vs normal; last close ₹3,525.80, +10.2% from the pivot (another base of the same kind, from 2026-09-09, broke out the same day) | no | clear uptrend, vs market, base length, consolidation, rs in base, rs recovery |
| Flat base | 2026-10-30 | Breakout on 2026-11-26 over the pivot ₹3,245.00 on volume +1662.8% vs normal; last close ₹3,525.80, +8.7% from the pivot | no | clear uptrend, flat length, consolidation, rs in base, rs recovery |
| Double bottom | 2026-08-11 | Breakout on 2026-09-08 over the pivot ₹3,406.30 on volume -45.0% vs normal; last close ₹3,525.80, +3.5% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Flat base | 2026-06-10 | Breakout on 2026-08-06 over the pivot ₹3,233.90 on volume +119.7% vs normal; last close ₹3,525.80, +9.0% from the pivot | no | flat depth |
| Double bottom | 2026-06-10 | Breakout on 2026-07-24 over the pivot ₹2,956.00 on volume -44.4% vs normal; last close ₹3,525.80, +19.3% from the pivot | no | vs market, base length, breakout volume, consolidation |
| Base on top of base | 2026-05-14 | Breakout on 2026-05-29 over the pivot ₹2,836.90 on volume +69.1% vs normal; last close ₹3,525.80, +24.3% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2025-11-17 | Breakout on 2026-04-29 over the pivot ₹2,505.10 on volume +12.6% vs normal; last close ₹3,525.80, +40.7% from the pivot | no | breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
