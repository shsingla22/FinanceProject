# INDIGO — InterGlobe Aviation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Breakout on 2026-12-11 over the pivot ₹5,765.00 on volume +50.8% vs normal; last close ₹5,793.00, +0.5% from the pivot.** Does not qualify — fails clear uptrend, second length, market new lows, consolidation.

**§11:** +0.5% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/INDIGO.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +16.6%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-11-10 (11.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹3,895.20 on 2026-03-23, with the Nifty 500 in a correction, and is +48.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.93x the average day of the 10 weeks before them — about the same — week by week 0.99x → 0.87x → 0.90x (mixed), while the price went +2.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (848,518 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 838,574 | 0.99x | -1.7% |
| 2026-12-11 | 5 | 740,735 | 0.87x | +4.6% |
| 2026-12-15 (in progress) | 2 | 761,706 | 0.90x | -0.5% |
| **The 3 weeks** | 12 | 784,996 | **0.93x** | **+2.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹5,793.00 | ₹5,822.00 | ₹3,895.20 | 0.5% | ₹5,354.18 | ₹5,141.47 | 877,225 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹5,420.00 |
| top +9% | 2026-11-25 | ₹5,765.00 |
| 2nd base low | 2026-12-03 | ₹5,429.00 |
| Pivot | 2026-11-25 | ₹5,765.00 |
| Breakout | 2026-12-11 | ₹5,820.00 |
| Last close | 2026-12-15 | ₹5,793.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-05): the left peak is 11.6% under the year's high ₹6,232.50 (2025-08-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-05): up 41.4% from ₹3,895.20 (2026-03-23) to ₹5,508.00 (2026-08-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 3.5%; the stock's usual weekly range 5.8%); ranges 4.5%, 5.4%, 5.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 92.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-05 over ₹5,280.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +9.2% over that pivot, to ₹5,765.00 on 2026-11-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹5,429.00 is 2.8% above the first base's pivot ₹5,280.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Market | When the bearish phase is over, this stock is the first to emerge to new highs. | on 2026-12-11 the stock closed at a 52-week high; the Nifty 500 stood 0.7% under its own | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | +50.8% against the 50-day average on 2026-12-11 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹5,820.00, +1.0% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.8% down from the top, 0.3 months from the start (2026-11-25) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-25 to 2026-12-10 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 99 (first third = 100); -0.6% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.6% under its 52-week high (2026-11-27) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-10: the stock +25.2%, the Nifty 500 +8.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-25 | Breakout on 2026-11-11 over the pivot ₹5,508.00 on volume +236.4% vs normal; last close ₹5,793.00, +5.2% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-08-05 | Breakout on 2026-11-05 over the pivot ₹5,280.00 on volume +238.9% vs normal; last close ₹5,793.00, +9.7% from the pivot | no | clear uptrend, depth, vs market, second bottom |
| Double bottom | 2026-07-03 | Breakout on 2026-08-03 over the pivot ₹5,363.00 on volume -15.8% vs normal; last close ₹5,793.00, +8.0% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume, rs in base, rs recovery |
| Cup with handle | 2026-02-11 | Breakout on 2026-06-15 over the pivot ₹4,748.30 on volume +66.5% vs normal; last close ₹5,793.00, +22.0% from the pivot | no | clear uptrend, prior uptrend, handle length, upper half, above 10wk, no wedge, handle drop, heavy selling, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-04-08 | Breakout on 2026-06-15 over the pivot ₹4,748.30 on volume +66.5% vs normal; last close ₹5,793.00, +22.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, three bottoms, rs recovery, rs outperform |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹4,512.90 on volume +231.6% vs normal; last close ₹5,793.00, +28.4% from the pivot | no | clear uptrend, prior uptrend, base length, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
