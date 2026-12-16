# ETERNAL — Eternal Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-03 over the pivot ₹348.35 on volume -32.8% vs normal; last close ₹408.60, +17.3% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails breakout volume.

**§11:** +17.3% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/ETERNAL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +40.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-07-23 (5.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹212.60 on 2026-03-16, with the Nifty 500 in a correction, and is +92.2% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 0.77x → 1.25x → 0.79x (mixed), while the price went +12.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (25,916,649 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 19,841,868 | 0.77x | +2.3% |
| 2026-12-11 | 5 | 32,302,083 | 1.25x | +9.8% |
| 2026-12-15 (in progress) | 2 | 20,595,244 | 0.79x | +0.1% |
| **The 3 weeks** | 12 | 25,159,187 | **0.97x** | **+12.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹408.60 | ₹412.65 | ₹212.60 | 1.0% | ₹362.94 | ₹319.17 | 25,892,803 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-21 | ₹335.90 |
| top +3% | 2026-09-23 | ₹344.40 |
| 2nd base low | 2026-10-23 | ₹301.75 |
| Pivot | 2026-11-02 | ₹348.35 |
| Breakout | 2026-11-03 | ₹349.45 |
| Last close | 2026-12-15 | ₹408.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-10-16): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-10-16): up 89.1% from ₹194.80 (2025-04-07) to ₹368.45 (2025-10-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 8.1%, 7.6%, 4.6%, 8.0%, 9.6%, 7.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 88.1% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-21 over ₹332.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.4% over that pivot, to ₹344.40 on 2026-09-23 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹301.75 is 9.4% under the first base's pivot ₹332.95 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-03 the stock closed at a 52-week high; the Nifty 500 stood 6.6% under its own | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -32.8% against the 50-day average on 2026-11-03 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹349.45, +0.3% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.4% down from the top, 1.0 months from the start (2026-09-23) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-09-23 to 2026-11-02 — a square box (4–7 weeks, 12.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 106 (first third = 100); +4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.5% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-02: the stock +39.3%, the Nifty 500 -1.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-23 | Breakout on 2026-10-29 over the pivot ₹332.70 on volume +2.1% vs normal; last close ₹408.60, +22.8% from the pivot | no | base length, breakout volume |
| Saucer with handle | 2025-10-16 | Breakout on 2026-09-21 over the pivot ₹332.95 on volume -35.3% vs normal; last close ₹408.60, +22.7% from the pivot | no | saucer shallow, vs market, above 10wk, breakout volume, heavy selling |
| Base on top of base | 2026-07-29 | Breakout on 2026-08-20 over the pivot ₹325.00 on volume +13.6% vs normal; last close ₹408.60, +25.7% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-02-10 | Breakout on 2026-07-28 over the pivot ₹300.35 on volume +115.0% vs normal; last close ₹408.60, +36.0% from the pivot | no | clear uptrend, vs market, rs recovery |
| Base on top of base | 2026-07-07 | Breakout on 2026-07-28 over the pivot ₹300.35 on volume +115.0% vs normal; last close ₹408.60, +36.0% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Flat base | 2026-04-29 | Breakout on 2026-07-01 over the pivot ₹267.50 on volume +103.6% vs normal; last close ₹408.60, +52.7% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Ascending base | 2026-03-25 | Breakout on 2026-07-01 over the pivot ₹265.40 on volume +103.6% vs normal; last close ₹408.60, +54.0% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |
| Double bottom | 2026-04-29 | Breakout on 2026-06-19 over the pivot ₹260.52 on volume -23.6% vs normal; last close ₹408.60, +56.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-05-27 | Breakout on 2026-06-19 over the pivot ₹262.50 on volume -23.6% vs normal; last close ₹408.60, +55.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-04-29 | Breakout on 2026-05-26 over the pivot ₹249.85 on volume -48.2% vs normal; last close ₹408.60, +63.5% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
