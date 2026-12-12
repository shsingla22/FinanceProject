# ALIVUS — Alivus Life Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-04 over the pivot ₹1,505.00 on volume +152.4% vs normal; last close ₹1,399.10, -7.0% from the pivot (the same base also meets the flat base rules).** Qualifies — every core rule passes.

**§11:** -7.0% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ALIVUS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +57.9%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-08-06 (5.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.40x → 0.88x → 0.57x (mixed), while the price went -2.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (309,068 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 125,018 | 0.40x | -1.7% |
| 2026-12-04 | 5 | 273,200 | 0.88x | -0.9% |
| 2026-12-08 (in progress) | 2 | 175,108 | 0.57x | -0.1% |
| **The 3 weeks** | 11 | 201,481 | **0.65x** | **-2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,399.10 | ₹1,574.00 | ₹819.00 | 11.1% | ₹1,397.04 | ₹1,279.18 | 309,466 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹1,214.40 |
| top +19% | 2026-08-11 | ₹1,418.00 |
| 2nd base low | 2026-10-23 | ₹1,208.10 |
| Pivot | 2026-11-02 | ₹1,505.00 |
| Breakout | 2026-11-04 | ₹1,520.70 |
| Last close | 2026-12-08 | ₹1,399.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-08): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-08): up 45.8% from ₹819.00 (2026-01-22) to ₹1,193.90 (2026-07-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 5.3%, 7.5%, 3.9%, 9.3%, 19.6%, 10.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 35.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-09-04, 2026-10-30, 2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-03 over ₹1,193.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +18.8% over that pivot, to ₹1,418.00 on 2026-08-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,208.10 is 1.2% above the first base's pivot ₹1,193.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 58 sessions (11.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-04 the stock closed at a 52-week high; the Nifty 500 stood 5.5% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +152.4% against the 50-day average on 2026-11-04 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,520.70, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.8% down from the top, 2.4 months from the start (2026-08-11) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.6 weeks, 2026-08-11 to 2026-11-03 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 105 then 106 (first third = 100); +11.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-03) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-03: the stock +38.5%, the Nifty 500 -1.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-08 | Second base forming for 21 sessions; pivot ₹1,574.00 is 12.5% above the last close ₹1,399.10 (the same base also meets the flat base rules) | no | market new lows, rs in base |
| Double bottom | 2026-08-31 | Breakout on 2026-11-02 over the pivot ₹1,446.00 on volume +498.2% vs normal; last close ₹1,399.10, -3.2% from the pivot | no | base length |
| Base on top of base | 2026-06-30 | Breakout on 2026-08-03 over the pivot ₹1,193.90 on volume +80.1% vs normal; last close ₹1,399.10, +17.2% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-05-11 | Breakout on 2026-06-30 over the pivot ₹1,124.90 on volume +128.3% vs normal; last close ₹1,399.10, +24.4% from the pivot | no | vs market, base length |
| Flat base | 2026-05-11 | Breakout on 2026-06-30 over the pivot ₹1,148.40 on volume +128.3% vs normal; last close ₹1,399.10, +21.8% from the pivot | yes | — |
| Base on top of base | 2026-04-08 | Breakout on 2026-05-06 over the pivot ₹1,096.00 on volume +142.1% vs normal; last close ₹1,399.10, +27.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Double bottom | 2026-02-03 | Breakout on 2026-03-25 over the pivot ₹969.90 on volume +52.8% vs normal; last close ₹1,399.10, +44.3% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery |
| Flat base | 2026-02-03 | Breakout on 2026-03-25 over the pivot ₹984.40 on volume +52.8% vs normal; last close ₹1,399.10, +42.1% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Base on top of base | 2025-12-15 | Breakout on 2026-01-28 over the pivot ₹928.00 on volume +10.0% vs normal; last close ₹1,399.10, +50.8% from the pivot | no | clear uptrend, prior uptrend, on top, breakout volume, rs recovery, rs outperform |
| Double bottom | 2025-11-17 | Breakout on 2025-12-15 over the pivot ₹910.15 on volume -45.0% vs normal; last close ₹1,399.10, +53.7% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
