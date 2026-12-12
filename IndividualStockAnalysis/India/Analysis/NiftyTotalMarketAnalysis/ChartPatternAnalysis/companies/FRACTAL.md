# FRACTAL — FRACTAL ANALYTICS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹853.20 on volume -28.6% vs normal; last close ₹847.20, -0.7% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume, rs recovery, rs outperform.

**§11:** -0.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/FRACTAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 514). Its size segment is the Nifty Microcap 250. Over the last year: the stock +0.0%, Nifty 500 +3.5%, Nifty Microcap 250 +16.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-02-16 (0.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.31x the average day of the 10 weeks before them — lighter — week by week 0.20x → 0.31x → 0.51x (rising), while the price went +3.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,196,252 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 235,925 | 0.20x | -1.1% |
| 2026-12-04 | 5 | 368,983 | 0.31x | +1.6% |
| 2026-12-08 (in progress) | 2 | 615,821 | 0.51x | +3.0% |
| **The 3 weeks** | 11 | 365,478 | **0.31x** | **+3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹847.20 | ₹1,118.00 | ₹696.30 | 24.2% | ₹785.17 | ₹832.84 | 1,160,947 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹835.65 |
| top +2% | 2026-11-04 | ₹845.00 |
| 2nd base low | 2026-11-11 | ₹781.00 |
| Pivot | 2026-11-05 | ₹853.20 |
| Breakout | 2026-12-07 | ₹854.05 |
| Last close | 2026-12-08 | ₹847.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-20): the left peak is 21.8% under the year's high ₹1,118.00 (2026-05-12) — a lower high: the stock was not rising into the base | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-20): up 19.1% from ₹733.70 (2026-03-02) to ₹873.90 (2026-08-20) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.0%; the stock's usual weekly range 8.4%); ranges 18.9%, 6.9%, 7.1%, 6.3%, 4.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 15.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-04 over ₹828.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.0% over that pivot, to ₹845.00 on 2026-11-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹781.00 is 5.8% under the first base's pivot ₹828.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock did not close at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -28.6% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹854.05, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.6% down from the top, 0.2 months from the start (2026-11-04) to the low (2026-11-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-04 to 2026-12-04 — a square box (4–7 weeks, 7.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); +0.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 30.2% over 22 weeks (2026-05-08 → 2026-10-09) and has improved for 8 weeks since; still 26.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock -19.8%, the Nifty 500 +7.0% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-20 | Breakout on 2026-11-04 over the pivot ₹828.70 on volume +2923.0% vs normal; last close ₹847.20, +2.2% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2026-08-20 | Breakout on 2026-11-04 over the pivot ₹828.70 on volume +2923.0% vs normal; last close ₹847.20, +2.2% from the pivot | no | clear uptrend, prior uptrend, base length, rs recovery, rs outperform |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-15 over the pivot ₹862.40; last close ₹847.20, -1.8% from the pivot | no | vs market, rounded, base length, upper half, no wedge, handle drop |
| Flat base | 2026-03-11 | Breakout on 2026-04-15 over the pivot ₹862.40; last close ₹847.20, -1.8% from the pivot | no | flat length |
| Double bottom | 2026-02-17 | Breakout on 2026-04-13 over the pivot ₹845.00; last close ₹847.20, +0.3% from the pivot | no | base length, shakeout, upper half, no wedge, handle drop |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
