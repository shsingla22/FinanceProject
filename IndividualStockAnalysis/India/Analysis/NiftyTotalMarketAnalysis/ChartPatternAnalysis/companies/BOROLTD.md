# BOROLTD — BOROSIL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 16 sessions; pivot ₹346.95 is 4.7% above the last close ₹331.45 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation.

![weekly chart with the general market](../charts/BOROLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 999). It ranks 999 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +6.4%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2020-07-22 (6.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹213.73 on 2026-03-23, with the Nifty 500 in a correction, and is +55.1% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.20x the average day of the 10 weeks before them — lighter — week by week 0.16x → 0.18x → 0.34x (rising), while the price went +1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (998,361 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 160,006 | 0.16x | -5.0% |
| 2026-12-04 | 5 | 177,912 | 0.18x | +2.9% |
| 2026-12-08 (in progress) | 2 | 337,734 | 0.34x | +3.6% |
| **The 3 weeks** | 11 | 200,459 | **0.20x** | **+1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹331.45 | ₹346.95 | ₹213.73 | 4.5% | ₹297.64 | ₹260.59 | 953,219 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-16 | ₹341.10 |
| top +4% | 2026-11-16 | ₹346.95 |
| 2nd base low | 2026-11-30 | ₹302.60 |
| Pivot | 2026-11-16 | ₹346.95 |
| Last close | 2026-12-08 | ₹331.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-11-04): the left peak is 29.6% under the year's high ₹515.90 (2024-11-06) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-11-04): up 28.6% from ₹282.65 (2025-02-18) to ₹363.40 (2025-11-04) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 9.5%, 8.1%, 7.2%, 7.5% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 29.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-11-16 over ₹334.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.9% over that pivot, to ₹346.95 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹302.60 is 9.4% under the first base's pivot ₹334.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 16 sessions (3.2 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 0.5 months from the start (2026-11-16) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-16 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 103 (first third = 100); +0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +51.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-11-04 | Breakout on 2026-11-16 over the pivot ₹334.00 on volume +467.0% vs normal; last close ₹331.45, -0.8% from the pivot | no | clear uptrend, prior uptrend, saucer shallow, vs market, shakeout, rs recovery |
| Base on top of base | 2026-07-13 | Breakout on 2026-09-30 over the pivot ₹289.00 on volume +69.2% vs normal; last close ₹331.45, +14.7% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |
| Cup with handle | 2026-08-25 | Breakout on 2026-09-28 over the pivot ₹274.86 on volume +142.4% vs normal; last close ₹331.45, +20.6% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, consolidation, rs recovery |
| Double bottom | 2026-08-25 | Breakout on 2026-09-28 over the pivot ₹274.86 on volume +142.4% vs normal; last close ₹331.45, +20.6% from the pivot | no | clear uptrend, vs market, base length, second bottom, consolidation, rs recovery |
| Ascending base | 2026-04-01 | Breakout on 2026-09-23 over the pivot ₹266.00 on volume -69.7% vs normal; last close ₹331.45, +24.6% from the pivot | no | clear uptrend, prior uptrend, market pullbacks, breakout volume, rs recovery |
| Cup with handle | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹255.00 on volume +103.3% vs normal; last close ₹331.45, +30.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge, rs recovery, rs outperform |
| Double bottom | 2026-07-13 | Breakout on 2026-08-20 over the pivot ₹255.00 on volume +103.3% vs normal; last close ₹331.45, +30.0% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Cup with handle | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹252.00 on volume +468.3% vs normal; last close ₹331.45, +31.5% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-04-17 | Breakout on 2026-07-13 over the pivot ₹252.00 on volume +468.3% vs normal; last close ₹331.45, +31.5% from the pivot | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-16 over the pivot ₹264.00 on volume -51.7% vs normal; last close ₹331.45, +25.5% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
