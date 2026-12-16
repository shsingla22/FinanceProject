# COFORGE — Coforge Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹2,185.60 on volume +37.4% vs normal; last close ₹2,286.50, +4.6% from the pivot.** Does not qualify — fails clear uptrend, market new lows, breakout volume.

**§11:** +4.6% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/COFORGE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +22.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-08-30 (22.3 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.80x the average day of the 10 weeks before them — heavier — week by week 3.16x → 0.95x → 0.52x (falling), while the price went +10.4%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,858,049 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 9,028,471 | 3.16x | +2.5% |
| 2026-12-11 | 5 | 2,702,818 | 0.95x | +6.9% |
| 2026-12-15 (in progress) | 2 | 1,493,344 | 0.52x | +0.8% |
| **The 3 weeks** | 12 | 5,136,928 | **1.80x** | **+10.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,286.50 | ₹2,302.60 | ₹1,008.10 | 0.7% | ₹2,083.26 | ₹1,810.92 | 3,582,560 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-13 | ₹1,929.00 |
| top +12% | 2026-11-02 | ₹2,112.20 |
| 2nd base low | 2026-11-26 | ₹1,945.60 |
| Pivot | 2026-11-25 | ₹2,185.60 |
| Breakout | 2026-12-07 | ₹2,252.00 |
| Last close | 2026-12-15 | ₹2,286.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-31): the left peak is the year's high; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-31): up 100.5% from ₹1,008.10 (2026-03-17) to ₹2,021.20 (2026-08-31) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.1%; the stock's usual weekly range 6.9%); ranges 5.3%, 4.5%, 9.6%, 11.6%, 6.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 31.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-11-20, 2026-12-04); 1 such down week(s) (2026-11-27) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-13 over ₹1,888.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.9% over that pivot, to ₹2,112.20 on 2026-11-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,945.60 is 3.1% above the first base's pivot ₹1,888.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +37.4% against the 50-day average on 2026-12-07 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹2,252.00, +3.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.9% down from the top, 0.8 months from the start (2026-11-02) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-02 to 2026-12-04 — a square box (4–7 weeks, 7.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 102 (first third = 100); -0.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 5.6% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +47.7%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-12-08 | Breakout on 2026-10-30 over the pivot ₹2,021.20 on volume +144.0% vs normal; last close ₹2,286.50, +13.1% from the pivot | no | saucer shallow, rounded, vs market, handle length, above 10wk, no wedge, handle drop, heavy selling |
| Flat base | 2026-08-31 | Breakout on 2026-10-30 over the pivot ₹2,021.20 on volume +144.0% vs normal; last close ₹2,286.50, +13.1% from the pivot | no | clear uptrend, flat depth |
| Cup with handle | 2026-08-31 | Breakout on 2026-10-13 over the pivot ₹1,888.00 on volume +65.6% vs normal; last close ₹2,286.50, +21.1% from the pivot | no | clear uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, no wedge, consolidation |
| Base on top of base | 2026-08-05 | Breakout on 2026-08-20 over the pivot ₹1,836.40 on volume +24.5% vs normal; last close ₹2,286.50, +24.5% from the pivot | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-02-03 | Breakout on 2026-07-28 over the pivot ₹1,569.00 on volume +364.7% vs normal; last close ₹2,286.50, +45.7% from the pivot | no | clear uptrend, vs market, above 10wk, heavy selling, rs outperform |
| Base on top of base | 2026-06-02 | Breakout on 2026-07-28 over the pivot ₹1,569.00 on volume +364.7% vs normal; last close ₹2,286.50, +45.7% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, market new lows, rs outperform |
| Double bottom | 2026-06-02 | Breakout on 2026-07-13 over the pivot ₹1,523.60 on volume +20.3% vs normal; last close ₹2,286.50, +50.1% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-05-08 over the pivot ₹1,334.90 on volume +140.8% vs normal; last close ₹2,286.50, +71.3% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
