# TECHM — Tech Mahindra Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-11-30 over the pivot ₹934.70 on volume -13.7% vs normal; last close ₹958.45, +2.5% from the pivot (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, breakout volume, rs in base.

**§11:** +2.5% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TECHM.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +24.7%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-08-28 (20.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.99x the average day of the 10 weeks before them — about the same — week by week 0.75x → 0.81x → 1.92x (rising), while the price went +9.8%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (6,130,046 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,611,232 | 0.75x | +3.9% |
| 2026-12-04 | 5 | 4,976,697 | 0.81x | +0.8% |
| 2026-12-08 (in progress) | 2 | 11,758,302 | 1.92x | +4.9% |
| **The 3 weeks** | 11 | 6,076,820 | **0.99x** | **+9.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹958.45 | ₹964.00 | ₹652.05 | 0.6% | ₹889.18 | ₹805.77 | 6,494,816 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-15 | ₹825.00 |
| top +12% | 2026-10-21 | ₹917.35 |
| 2nd base low | 2026-11-19 | ₹849.25 |
| Pivot | 2026-11-27 | ₹934.70 |
| Breakout | 2026-11-30 | ₹950.50 |
| Last close | 2026-12-08 | ₹958.45 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-30): the left peak is 9.0% under the year's high ₹927.00 (2026-02-03); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-30): up 29.3% from ₹652.05 (2026-03-09) to ₹843.30 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.1%; the stock's usual weekly range 5.2%); ranges 5.2%, 4.5%, 5.4%, 3.9%, 5.4%, 6.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 80.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-16); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-10-15 over ₹816.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.3% over that pivot, to ₹917.35 on 2026-10-21 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹849.25 is 4.0% above the first base's pivot ₹816.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 27 sessions (5.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-11-30 the stock closed at a 52-week high; the Nifty 500 stood 0.0% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | -13.7% against the 50-day average on 2026-11-30 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹950.50, +1.7% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.4% down from the top, 1.0 months from the start (2026-10-21) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.4 weeks, 2026-10-21 to 2026-11-27 — a square box (4–7 weeks, 7.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 90 (first third = 100); -9.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 9.3% under its 52-week high (2026-10-23) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +24.6%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-02-03 | Breakout on 2026-10-16 over the pivot ₹843.30 on volume +790.3% vs normal; last close ₹958.45, +13.7% from the pivot | no | saucer shallow, vs market, handle length, upper half, above 10wk |
| Base on top of base | 2026-07-29 | Breakout on 2026-10-16 over the pivot ₹843.30 on volume +790.3% vs normal; last close ₹958.45, +13.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-07-30 | Breakout on 2026-10-15 over the pivot ₹816.60 on volume +279.4% vs normal; last close ₹958.45, +17.4% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, second bottom, upper half, above 10wk |
| Cup with handle | 2026-06-02 | Breakout on 2026-07-28 over the pivot ₹807.30 on volume +81.2% vs normal; last close ₹958.45, +18.7% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, no wedge, rs outperform |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-28 over the pivot ₹807.30 on volume +81.2% vs normal; last close ₹958.45, +18.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs outperform |
| Ascending base | 2026-04-20 | Breakout on 2026-07-28 over the pivot ₹794.50 on volume +81.2% vs normal; last close ₹958.45, +20.6% from the pivot | no | clear uptrend, prior uptrend, higher lows, market pullbacks, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹738.40 on volume -5.9% vs normal; last close ₹958.45, +29.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, rs in base, rs outperform |
| Double bottom | 2026-04-20 | Breakout on 2026-06-01 over the pivot ₹753.40 on volume +119.2% vs normal; last close ₹958.45, +27.2% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Flat base | 2026-04-20 | Breakout on 2026-06-01 over the pivot ₹765.65 on volume +119.2% vs normal; last close ₹958.45, +25.2% from the pivot | no | clear uptrend, prior uptrend |
| Base on top of base | 2025-12-22 | Breakout on 2026-01-16 over the pivot ₹824.90 on volume +115.5% vs normal; last close ₹958.45, +16.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2025-06-18 | Breakout on 2025-12-18 over the pivot ₹797.85 on volume -7.1% vs normal; last close ₹958.45, +20.1% from the pivot | no | clear uptrend, vs market, shakeout, upper half, no wedge, breakout volume, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
