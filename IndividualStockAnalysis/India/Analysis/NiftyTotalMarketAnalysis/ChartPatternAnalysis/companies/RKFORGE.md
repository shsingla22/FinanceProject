# RKFORGE — Ramkrishna Forgings Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-12 over the pivot ₹772.80 on volume +127.5% vs normal; last close ₹913.70, +18.2% from the pivot.** Does not qualify — fails clear uptrend, short advance.

**§11:** +18.2% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/RKFORGE.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +73.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-05-05 (22.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.17x the average day of the 10 weeks before them — about the same — week by week 0.88x → 0.72x → 3.02x (mixed), while the price went +17.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (953,811 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 839,592 | 0.88x | +2.7% |
| 2026-12-11 | 5 | 687,693 | 0.72x | +4.6% |
| 2026-12-15 (in progress) | 2 | 2,876,314 | 3.02x | +8.9% |
| **The 3 weeks** | 12 | 1,115,754 | **1.17x** | **+17.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹913.70 | ₹921.95 | ₹460.15 | 0.9% | ₹751.99 | ₹683.24 | 1,059,606 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-07-27 | ₹625.45 |
| top +26% | 2026-08-10 | ₹763.50 |
| 2nd base low | 2026-10-26 | ₹571.10 |
| Pivot | 2026-08-19 | ₹772.80 |
| Breakout | 2026-11-12 | ₹785.60 |
| Last close | 2026-12-15 | ₹913.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-05-05): the left peak is 8.6% under the year's high ₹691.50 (2025-06-30); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-05-05): up 37.3% from ₹460.15 (2026-03-23) to ₹632.00 (2026-05-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.8%; the stock's usual weekly range 6.4%); ranges 8.4%, 4.1%, 19.6%, 17.4%, 9.3%, 12.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-23) traded 56.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 5 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07, 2026-10-30, 2026-11-08, 2026-11-13); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-07-27 over ₹607.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +25.8% over that pivot, to ₹763.50 on 2026-08-10 | ❌ **fail** |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹571.10 is 5.9% under the first base's pivot ₹607.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 65 sessions (13.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-12 the stock closed at a 52-week high; the Nifty 500 stood 1.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +127.5% against the 50-day average on 2026-11-12 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹785.60, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 25.2% down from the top, 2.5 months from the start (2026-08-10) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.0 weeks, 2026-08-10 to 2026-11-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 96 (first third = 100); +3.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-11-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-11: the stock +31.4%, the Nifty 500 +6.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-05-05 | Breakout on 2026-07-29 over the pivot ₹641.00 on volume +47.6% vs normal; last close ₹913.70, +42.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows |
| Cup with handle | 2026-05-05 | Breakout on 2026-07-27 over the pivot ₹607.00 on volume +1342.9% vs normal; last close ₹913.70, +50.5% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-06-12 | Breakout on 2026-07-27 over the pivot ₹607.00 on volume +1342.9% vs normal; last close ₹913.70, +50.5% from the pivot | no | clear uptrend, market new lows |
| Double bottom | 2026-05-05 | Breakout on 2026-06-12 over the pivot ₹584.50 on volume +14.3% vs normal; last close ₹913.70, +56.3% from the pivot | no | clear uptrend, vs market, base length, breakout volume, consolidation |
| Double bottom | 2025-06-30 | Breakout on 2026-04-28 over the pivot ₹583.90 on volume +890.9% vs normal; last close ₹913.70, +56.5% from the pivot | no | clear uptrend, prior uptrend, base length, middle, rs recovery |
| Double bottom | 2025-11-13 | Breakout on 2026-02-03 over the pivot ₹542.60 on volume +349.0% vs normal; last close ₹913.70, +68.4% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-01-02 | Breakout on 2026-02-03 over the pivot ₹542.60 on volume +349.0% vs normal; last close ₹913.70, +68.4% from the pivot | no | clear uptrend, prior uptrend, flat length, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
