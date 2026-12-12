# BBTC — Bombay Burmah Trading Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-08-27 over the pivot ₹1,558.00 on volume +41987.1% vs normal; last close ₹1,319.70, -15.3% from the pivot — since fallen below the base's last low.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

**§11:** -15.3% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/BBTC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -27.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-04-03 (30.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.18x the average day of the 10 weeks before them — lighter — week by week 0.23x → 0.17x → 0.07x (falling), while the price went +0.7%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (283,694 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 65,935 | 0.23x | -0.8% |
| 2026-12-04 | 5 | 49,191 | 0.17x | +0.3% |
| 2026-12-08 (in progress) | 2 | 20,453 | 0.07x | +1.2% |
| **The 3 weeks** | 11 | 50,055 | **0.18x** | **+0.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,319.70 | ₹1,940.00 | ₹1,107.50 | 32.0% | ₹1,256.17 | ₹1,414.36 | 182,309 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-03 | ₹1,537.20 |
| top +2% | 2026-08-03 | ₹1,558.00 |
| 2nd base low | 2026-08-25 | ₹1,419.20 |
| Pivot | 2026-08-03 | ₹1,558.00 |
| Breakout | 2026-08-27 | ₹1,613.60 |
| Last close | 2026-12-08 | ₹1,319.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-06-23): the left peak is 23.9% under the year's high ₹2,135.00 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-06-23): up 23.5% from ₹1,314.60 (2026-03-30) to ₹1,623.90 (2026-06-23) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 4.5%, 5.6%, 4.0%, 14.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-08-21) traded 4.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-03 over ₹1,531.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.7% over that pivot, to ₹1,558.00 on 2026-08-03 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,419.20 is 7.3% under the first base's pivot ₹1,531.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-08-27 the stock did not close at a 52-week high; the Nifty 500 stood 2.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +41987.1% against the 50-day average on 2026-08-27 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,613.60, +3.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.9% down from the top, 0.7 months from the start (2026-08-03) to the low (2026-08-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-08-03 to 2026-08-26 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-08-14), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 96 (first third = 100); -4.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 31.0% over 44 weeks (2025-10-24 → 2026-08-26) and has improved for 0 weeks since; still 31.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-26: the stock -20.1%, the Nifty 500 +1.1% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-23 | Breakout on 2026-08-03 over the pivot ₹1,531.70 on volume +230.2% vs normal; last close ₹1,319.70, -13.8% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, base length, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
