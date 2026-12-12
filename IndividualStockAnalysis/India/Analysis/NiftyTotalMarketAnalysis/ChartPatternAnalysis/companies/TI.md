# TI — Tilaknagar Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-09-23 over the pivot ₹594.55 on volume +66.5% vs normal; last close ₹592.25, -0.4% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend.

**§11:** -0.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +25.6%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-07-16 (16.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.11x the average day of the 10 weeks before them — about the same — week by week 1.27x → 0.49x → 2.32x (mixed), while the price went +9.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (889,848 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,129,178 | 1.27x | -1.1% |
| 2026-12-04 | 5 | 436,012 | 0.49x | +2.2% |
| 2026-12-08 (in progress) | 2 | 2,061,759 | 2.32x | +7.9% |
| **The 3 weeks** | 11 | 983,663 | **1.11x** | **+9.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹592.25 | ₹607.80 | ₹381.55 | 2.6% | ₹528.56 | ₹503.45 | 853,378 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-04 | ₹491.15 |
| top +19% | 2026-08-14 | ₹583.75 |
| 2nd base low | 2026-09-16 | ₹500.65 |
| Pivot | 2026-08-25 | ₹594.55 |
| Breakout | 2026-09-23 | ₹601.50 |
| Last close | 2026-12-08 | ₹592.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-20): the left peak is 10.9% under the year's high ₹549.70 (2025-10-31) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-20): up 114.9% from ₹228.00 (2025-04-09) to ₹489.90 (2026-04-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 4.6%, 8.5%, 10.7%, 5.6%, 13.2%, 7.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-11) traded 37.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-08-14); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-04 over ₹489.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.2% over that pivot, to ₹583.75 on 2026-08-14 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹500.65 is 2.2% above the first base's pivot ₹489.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 2 new three-month low(s) during the second base (the last on 2026-09-15) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-09-23 the stock closed at a 52-week high; the Nifty 500 stood 4.8% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +66.5% against the 50-day average on 2026-09-23 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹601.50, +1.2% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.2% down from the top, 1.1 months from the start (2026-08-14) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-08-14 to 2026-09-22 — a square box (4–7 weeks, 14.2% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14, 2026-09-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 103 (first third = 100); +4.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-09-22) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-22: the stock +27.4%, the Nifty 500 +4.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.6% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-08-04 over the pivot ₹489.90 on volume +324.6% vs normal; last close ₹592.25, +20.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, three bottoms |
| Base on top of base | 2026-06-30 | Breakout on 2026-07-29 over the pivot ₹460.00 on volume +427.3% vs normal; last close ₹592.25, +28.8% from the pivot | no | clear uptrend, market new lows |
| Double bottom | 2026-04-20 | Breakout on 2026-06-30 over the pivot ₹452.65 on volume +77.0% vs normal; last close ₹592.25, +30.8% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-03-11 | Breakout on 2026-04-17 over the pivot ₹452.40 on volume +208.4% vs normal; last close ₹592.25, +30.9% from the pivot | no | clear uptrend, depth, rounded, base length, shakeout, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-03-11 | Breakout on 2026-04-17 over the pivot ₹461.95 on volume +208.4% vs normal; last close ₹592.25, +28.2% from the pivot (another base of the same kind, from 2026-02-05, broke out the same day) | no | clear uptrend, depth, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-02-05 | Breakout on 2026-04-17 over the pivot ₹464.70 on volume +208.4% vs normal; last close ₹592.25, +27.4% from the pivot | no | clear uptrend, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
