# DRREDDY — Dr. Reddy's Laboratories Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-07 over the pivot ₹1,408.60 on volume +159.0% vs normal; last close ₹1,446.80, +2.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, market new lows, rs in base.

**§11:** +2.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/DRREDDY.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +13.5%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2003-05-30 (23.5 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.20x the average day of the 10 weeks before them — about the same — week by week 0.61x → 1.38x → 1.94x (rising), while the price went +4.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,165,175 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,328,720 | 0.61x | -0.6% |
| 2026-12-04 | 5 | 2,977,396 | 1.38x | +0.1% |
| 2026-12-08 (in progress) | 2 | 4,203,244 | 1.94x | +4.6% |
| **The 3 weeks** | 11 | 2,600,759 | **1.20x** | **+4.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,446.80 | ₹1,452.30 | ₹1,101.00 | 0.4% | ₹1,336.38 | ₹1,263.78 | 2,273,209 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-26 | ₹1,310.90 |
| top +10% | 2026-11-04 | ₹1,376.70 |
| 2nd base low | 2026-12-02 | ₹1,348.20 |
| Pivot | 2026-12-04 | ₹1,408.60 |
| Breakout | 2026-12-07 | ₹1,437.00 |
| Last close | 2026-12-08 | ₹1,446.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-29): the left peak is 11.5% under the year's high ₹1,414.90 (2026-06-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-29): up 13.8% from ₹1,101.00 (2026-07-23) to ₹1,252.80 (2026-09-29) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 2.6%; the stock's usual weekly range 4.3%); ranges 3.5%, 2.5%, 2.7%, 2.4%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-08) traded 113.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30, 2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-26 over ₹1,252.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.9% over that pivot, to ₹1,376.70 on 2026-11-04 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,348.20 is 7.6% above the first base's pivot ₹1,252.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 22 sessions (4.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-07 the stock closed at a 52-week high; the Nifty 500 stood 0.6% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +159.0% against the 50-day average on 2026-12-07 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,437.00, +2.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 2.1% down from the top, 0.9 months from the start (2026-11-04) to the low (2026-12-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.4 weeks, 2026-11-04 to 2026-12-04 — a square box (4–7 weeks, 2.1% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 99 (first third = 100); -1.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.9% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-04: the stock +9.2%, the Nifty 500 +7.0% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-09-29 | Breakout on 2026-10-26 over the pivot ₹1,252.80 on volume +467.2% vs normal; last close ₹1,446.80, +15.5% from the pivot | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery |
| Cup with handle | 2026-04-29 | Breakout on 2026-06-25 over the pivot ₹1,346.80 on volume -28.7% vs normal; last close ₹1,446.80, +7.4% from the pivot | no | prior uptrend, depth, vs market, rounded, base length, upper half, above 10wk, no wedge, breakout volume, rs in base |
| Double bottom | 2026-04-29 | Breakout on 2026-06-25 over the pivot ₹1,346.80 on volume -28.7% vs normal; last close ₹1,446.80, +7.4% from the pivot | no | prior uptrend, depth, vs market, base length, second bottom, breakout volume, rs in base |
| Ascending base | 2025-09-19 | Breakout on 2026-04-28 over the pivot ₹1,337.30 on volume +7.9% vs normal; last close ₹1,446.80, +8.2% from the pivot | no | clear uptrend, higher lows, market pullbacks, breakout volume |
| Double bottom | 2025-10-23 | Breakout on 2026-02-23 over the pivot ₹1,293.00 on volume +26.2% vs normal; last close ₹1,446.80, +11.9% from the pivot (another base of the same kind, from 2025-09-19, broke out the same day) | no | prior uptrend, depth, breakout volume, three bottoms, rs recovery |
| Cup with handle | 2025-10-23 | Breakout on 2026-02-17 over the pivot ₹1,283.50 on volume -54.6% vs normal; last close ₹1,446.80, +12.7% from the pivot | no | prior uptrend, depth, rounded, shakeout, no wedge, breakout volume, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
