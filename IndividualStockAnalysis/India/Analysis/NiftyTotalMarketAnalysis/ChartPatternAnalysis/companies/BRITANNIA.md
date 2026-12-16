# BRITANNIA — Britannia Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹5,213.40 is 7.3% above the last close ₹4,858.80.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BRITANNIA.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -17.4%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1998-11-05 (28.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.40x the average day of the 10 weeks before them — heavier — week by week 1.89x → 1.16x → 0.77x (falling), while the price went -4.1%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (310,490 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 586,187 | 1.89x | -3.3% |
| 2026-12-11 | 5 | 359,999 | 1.16x | +1.2% |
| 2026-12-15 (in progress) | 2 | 239,337 | 0.77x | -2.0% |
| **The 3 weeks** | 12 | 434,134 | **1.40x** | **-4.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,858.80 | ₹6,271.00 | ₹4,499.90 | 22.5% | ₹4,815.42 | ₹5,078.69 | 340,932 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-26 | ₹5,185.00 |
| top +2% | 2026-11-26 | ₹5,213.40 |
| 2nd base low | 2026-12-03 | ₹4,802.50 |
| Pivot | 2026-11-26 | ₹5,213.40 |
| Last close | 2026-12-15 | ₹4,858.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-13): the left peak is 10.2% under the year's high ₹6,336.00 (2025-09-04) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-13): up 13.0% from ₹5,035.00 (2026-06-04) to ₹5,689.50 (2026-08-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 2.4%; the stock's usual weekly range 3.9%); ranges 7.6%, 7.3%, 3.4%, 3.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 25.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-26 over ₹5,098.30 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.3% over that pivot, to ₹5,213.40 on 2026-11-26 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹4,802.50 is 5.8% under the first base's pivot ₹5,098.30 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.9% down from the top, 0.2 months from the start (2026-11-26) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-26 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 97 (first third = 100); -5.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.3% over 35 weeks (2026-03-13 → 2026-11-13) and has improved for 5 weeks since; still 26.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -6.6%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-13 | Breakout on 2026-11-26 over the pivot ₹5,098.30 on volume +187.9% vs normal; last close ₹4,858.80, -4.7% from the pivot | no | clear uptrend, prior uptrend, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Flat base | 2026-10-15 | Breakout on 2026-11-26 over the pivot ₹5,098.30 on volume +187.9% vs normal; last close ₹4,858.80, -4.7% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Cup with handle | 2025-09-04 | Breakout on 2026-02-18 over the pivot ₹6,156.00 on volume -36.9% vs normal; last close ₹4,858.80, -21.1% from the pivot — since fallen below the base's last low | no | depth, rounded, shakeout, upper half, no wedge, breakout volume, heavy selling, three bottoms |
| Double bottom | 2025-09-04 | Breakout on 2026-02-11 over the pivot ₹5,975.50 on volume +158.8% vs normal; last close ₹4,858.80, -18.7% from the pivot — since fallen below the base's last low | no | depth, shakeout, upper half, above 10wk, heavy selling, three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
