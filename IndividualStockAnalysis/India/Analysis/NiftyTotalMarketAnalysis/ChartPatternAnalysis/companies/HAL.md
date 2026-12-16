# HAL — Hindustan Aeronautics Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹5,696.00 is 3.4% above the last close ₹5,509.50.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/HAL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +28.0%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2018-03-28 (8.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings). It made its 52-week low ₹3,479.10 on 2026-03-30, with the Nifty 500 in a correction, and is +58.4% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.54x the average day of the 10 weeks before them — heavier — week by week 2.22x → 1.18x → 0.74x (falling), while the price went +8.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (846,203 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,880,135 | 2.22x | +7.4% |
| 2026-12-11 | 5 | 998,932 | 1.18x | +0.6% |
| 2026-12-15 (in progress) | 2 | 629,638 | 0.74x | +0.5% |
| **The 3 weeks** | 12 | 1,304,551 | **1.54x** | **+8.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,509.50 | ₹5,696.00 | ₹3,479.10 | 3.3% | ₹5,069.15 | ₹4,775.22 | 967,162 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-30 | ₹5,274.20 |
| top +7% | 2026-12-02 | ₹5,488.00 |
| 2nd base low | 2026-12-08 | ₹5,393.00 |
| Pivot | 2026-12-10 | ₹5,696.00 |
| Last close | 2026-12-15 | ₹5,509.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-17): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-17): up 48.0% from ₹3,479.10 (2026-03-30) to ₹5,149.90 (2026-08-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 3 (range ≤ 3.2%; the stock's usual weekly range 5.3%); ranges 7.7%, 5.5%, 2.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 69.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-30 over ₹5,149.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +6.6% over that pivot, to ₹5,488.00 on 2026-12-02 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹5,393.00 is 4.7% above the first base's pivot ₹5,149.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 1.7% down from the top, 0.2 months from the start (2026-12-02) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-12-02 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 100 (first third = 100); +0.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-12-15) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +28.6%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +7.3% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-17 | Breakout on 2026-11-30 over the pivot ₹5,149.90 on volume +287.1% vs normal; last close ₹5,509.50, +7.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, three bottoms |
| Base on top of base | 2026-10-16 | Breakout on 2026-11-04 over the pivot ₹5,012.00 on volume +66.3% vs normal; last close ₹5,509.50, +9.9% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-08-17 | Breakout on 2026-10-14 over the pivot ₹4,890.00 on volume -21.5% vs normal; last close ₹5,509.50, +12.7% from the pivot | no | depth, base length, upper half, above 10wk, breakout volume |
| Flat base | 2026-05-08 | Breakout on 2026-08-06 over the pivot ₹4,836.30 on volume +492.5% vs normal; last close ₹5,509.50, +13.9% from the pivot | no | clear uptrend, rs outperform |
| Cup with handle | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,535.00 on volume -30.3% vs normal; last close ₹5,509.50, +21.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge, breakout volume |
| Double bottom | 2026-05-08 | Breakout on 2026-07-21 over the pivot ₹4,524.90 on volume -30.3% vs normal; last close ₹5,509.50, +21.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, shakeout, upper half, breakout volume |
| Base on top of base | 2026-04-17 | Breakout on 2026-05-04 over the pivot ₹4,413.00 on volume +91.1% vs normal; last close ₹5,509.50, +24.8% from the pivot | no | clear uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-01 | Breakout on 2026-04-16 over the pivot ₹4,296.00 on volume +22.0% vs normal; last close ₹5,509.50, +28.2% from the pivot | no | clear uptrend, vs market, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
