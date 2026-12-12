# TRENT — Trent Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-02 over the pivot ₹3,399.70 on volume +130.3% vs normal; last close ₹3,302.00, -2.9% from the pivot.** Does not qualify — fails clear uptrend, on top.

**§11:** -2.9% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/TRENT.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +17.2%, Nifty 500 +2.0%, Nifty 100 +0.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-06-07 (22.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.98x the average day of the 10 weeks before them — about the same — week by week 0.84x → 1.23x → 0.61x (mixed), while the price went +1.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,096,292 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 915,987 | 0.84x | +0.5% |
| 2026-12-04 | 5 | 1,352,989 | 1.23x | +2.5% |
| 2026-12-08 (in progress) | 2 | 666,962 | 0.61x | -1.6% |
| **The 3 weeks** | 11 | 1,069,347 | **0.98x** | **+1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,302.00 | ₹3,465.00 | ₹2,183.67 | 4.7% | ₹3,102.98 | ₹2,972.32 | 1,152,560 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-06-17 | ₹3,102.80 |
| top +15% | 2026-07-02 | ₹3,344.90 |
| 2nd base low | 2026-10-01 | ₹2,545.80 |
| Pivot | 2026-07-03 | ₹3,399.70 |
| Breakout | 2026-12-02 | ₹3,450.00 |
| Last close | 2026-12-08 | ₹3,302.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-22): the left peak is 28.2% under the year's high ₹4,174.00 (2025-06-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-22): up 37.3% from ₹2,183.67 (2026-03-30) to ₹2,998.67 (2026-04-22) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 12.3%, 4.6%, 6.7%, 4.0%, 4.7%, 5.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 48.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-06-19, 2026-10-09, 2026-10-30); 1 such down week(s) (2026-07-10) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-06-17 over ₹2,903.33 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.2% over that pivot, to ₹3,344.90 on 2026-07-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,545.80 is 12.3% under the first base's pivot ₹2,903.33 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 105 sessions (21.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-02 the stock closed at a 52-week high; the Nifty 500 stood 1.4% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +130.3% against the 50-day average on 2026-12-02 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹3,450.00, +1.5% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 23.9% down from the top, 3.0 months from the start (2026-07-02) to the low (2026-10-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 21.0 weeks, 2026-07-02 to 2026-12-01 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-07-10); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-09-18, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 105 (first third = 100); -4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.4% under its 52-week high (2026-07-03), back from a 17.7% fall — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-01: the stock +20.0%, the Nifty 500 +8.1% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-07-03 | Breakout on 2026-11-20 over the pivot ₹3,244.50 on volume +37.3% vs normal; last close ₹3,302.00, +1.8% from the pivot | no | clear uptrend, vs market, breakout volume, rs recovery |
| Cup with handle | 2026-08-06 | Breakout on 2026-10-30 over the pivot ₹3,004.70 on volume +408.6% vs normal; last close ₹3,302.00, +9.9% from the pivot | no | clear uptrend, vs market, rounded, upper half, above 10wk, rs recovery |
| Double bottom | 2026-04-22 | Breakout on 2026-06-17 over the pivot ₹2,903.33 on volume +238.2% vs normal; last close ₹3,302.00, +13.7% from the pivot | no | clear uptrend, depth, vs market, base length, rs recovery |
| Flat base | 2026-04-22 | Breakout on 2026-06-17 over the pivot ₹2,998.67 on volume +238.2% vs normal; last close ₹3,302.00, +10.1% from the pivot | no | clear uptrend, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
