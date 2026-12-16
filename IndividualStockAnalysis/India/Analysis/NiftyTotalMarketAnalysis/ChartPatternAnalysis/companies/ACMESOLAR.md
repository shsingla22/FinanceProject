# ACMESOLAR — ACME Solar Holdings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 59 sessions; pivot ₹476.90 is 17.3% above the last close ₹406.45.** Does not qualify — fails on top, rs in base, rs recovery.

![weekly chart with the general market](../charts/ACMESOLAR.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +87.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-13 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.70x the average day of the 10 weeks before them — lighter — week by week 0.83x → 0.52x → 0.82x (mixed), while the price went -4.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,306,241 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,089,265 | 0.83x | -5.1% |
| 2026-12-11 | 5 | 675,233 | 0.52x | -0.6% |
| 2026-12-15 (in progress) | 2 | 1,065,340 | 0.82x | +1.1% |
| **The 3 weeks** | 12 | 912,764 | **0.70x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹406.45 | ₹476.90 | ₹195.90 | 14.8% | ₹404.93 | ₹390.26 | 951,360 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-04 | ₹418.00 |
| top +13% | 2026-09-21 | ₹464.45 |
| 2nd base low | 2026-10-26 | ₹366.30 |
| Pivot | 2026-09-22 | ₹476.90 |
| Last close | 2026-12-15 | ₹406.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-14): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-14): up 103.5% from ₹195.90 (2026-01-27) to ₹398.65 (2026-07-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 6.0%, 4.3%, 6.4%, 8.8%, 3.6%, 4.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 87.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-09-04 over ₹411.50 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.9% over that pivot, to ₹464.45 on 2026-09-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹366.30 is 11.0% under the first base's pivot ₹411.50 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 59 sessions (11.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 21.1% down from the top, 1.1 months from the start (2026-09-21) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.8 weeks, 2026-09-21 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 90 (first third = 100); -14.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.1% over 10 weeks (2026-10-01 → 2026-12-11) and has improved for 1 weeks since; still 15.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +17.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-30 | Second base forming for 12 sessions; pivot ₹436.60 is 7.4% above the last close ₹406.45 | no | second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-10-29 | Breakout on 2026-11-30 over the pivot ₹432.50 on volume +10.3% vs normal; last close ₹406.45, -6.0% from the pivot | no | flat length, breakout volume |
| Base on top of base | 2026-08-20 | Breakout on 2026-09-04 over the pivot ₹411.50 on volume +199.2% vs normal; last close ₹406.45, -1.2% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Cup with handle | 2026-07-14 | Breakout on 2026-08-20 over the pivot ₹391.05 on volume +390.4% vs normal; last close ₹406.45, +3.9% from the pivot | no | vs market, rounded, base length, shakeout, upper half, above 10wk |
| Base on top of base | 2026-06-05 | Breakout on 2026-06-29 over the pivot ₹366.30 on volume +89.4% vs normal; last close ₹406.45, +11.0% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-04-24 | Breakout on 2026-06-02 over the pivot ₹324.40 on volume +444.0% vs normal; last close ₹406.45, +25.3% from the pivot | no | clear uptrend, flat depth |
| Base on top of base | 2026-03-13 | Breakout on 2026-04-02 over the pivot ₹274.00 on volume +119.2% vs normal; last close ₹406.45, +48.3% from the pivot | no | clear uptrend, second length, consolidation, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-03-13 over the pivot ₹243.44 on volume +1949.7% vs normal; last close ₹406.45, +67.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-03-12 over the pivot ₹237.80 on volume +72.1% vs normal; last close ₹406.45, +70.9% from the pivot | no | clear uptrend, depth, base length, rs recovery, rs outperform |
| Cup with handle | 2025-12-24 | Breakout on 2026-02-10 over the pivot ₹231.82 on volume +18.5% vs normal; last close ₹406.45, +75.3% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
