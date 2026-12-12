# HONASA — Honasa Consumer Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹561.00 is 6.6% above the last close ₹526.35.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/HONASA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +91.4%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2023-11-07 (3.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.62x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.79x → 0.35x (mixed), while the price went +0.2%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,216,130 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,619,232 | 0.73x | -2.4% |
| 2026-12-04 | 5 | 1,743,610 | 0.79x | +8.2% |
| 2026-12-11 | 5 | 781,916 | 0.35x | -5.1% |
| **The 3 weeks** | 14 | 1,364,611 | **0.62x** | **+0.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹526.35 | ₹561.00 | ₹248.40 | 6.2% | ₹488.59 | ₹462.95 | 1,875,378 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-03 | ₹457.20 |
| top +19% | 2026-11-23 | ₹543.00 |
| 2nd base low | 2026-11-27 | ₹507.75 |
| Pivot | 2026-12-04 | ₹561.00 |
| Last close | 2026-12-11 | ₹526.35 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-06): the left peak is 3.3% under the year's high ₹509.80 (2026-08-14); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-06): up 98.5% from ₹248.40 (2025-12-11) to ₹493.00 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.4%; the stock's usual weekly range 7.4%); ranges 9.2%, 8.3%, 6.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 85.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-03 over ₹456.75 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.9% over that pivot, to ₹543.00 on 2026-11-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹507.75 is 11.2% above the first base's pivot ₹456.75 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.5% down from the top, 0.1 months from the start (2026-11-23) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-23 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 108 then 102 (first third = 100); +1.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.7% under its 52-week high (2026-12-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +26.0%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-14 | Breakout on 2026-11-17 over the pivot ₹516.95 on volume +78.3% vs normal; last close ₹526.35, +1.8% from the pivot | no | flat depth |
| Double bottom | 2026-08-14 | Breakout on 2026-11-12 over the pivot ₹492.60 on volume -11.1% vs normal; last close ₹526.35, +6.9% from the pivot | no | depth, breakout volume |
| Cup with handle | 2026-10-06 | Breakout on 2026-11-03 over the pivot ₹456.75 on volume -65.7% vs normal; last close ₹526.35, +15.2% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, breakout volume, consolidation |
| Flat base | 2026-07-14 | Breakout on 2026-08-14 over the pivot ₹491.35 on volume +1254.6% vs normal; last close ₹526.35, +7.1% from the pivot | no | flat length |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-29 over the pivot ₹438.35 on volume +128.0% vs normal; last close ₹526.35, +20.1% from the pivot | no | market new lows |
| Flat base | 2026-04-22 | Breakout on 2026-05-22 over the pivot ₹364.70 on volume +7328.3% vs normal; last close ₹526.35, +44.3% from the pivot | no | flat length |
| Base on top of base | 2026-01-06 | Breakout on 2026-04-09 over the pivot ₹319.00 on volume +870.8% vs normal; last close ₹526.35, +65.0% from the pivot (the same base also meets the ascending base rules) | no | clear uptrend, on top |
| Base on top of base | 2026-02-16 | Breakout on 2026-04-08 over the pivot ₹312.90 on volume -0.1% vs normal; last close ₹526.35, +68.2% from the pivot | no | clear uptrend, on top, breakout volume, consolidation |
| Double bottom | 2025-09-17 | Breakout on 2026-02-16 over the pivot ₹299.00 on volume +101.1% vs normal; last close ₹526.35, +76.0% from the pivot | no | clear uptrend, vs market, three bottoms, rs recovery |
| Cup with handle | 2025-11-13 | Breakout on 2026-01-06 over the pivot ₹299.40 on volume -27.1% vs normal; last close ₹526.35, +75.8% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
