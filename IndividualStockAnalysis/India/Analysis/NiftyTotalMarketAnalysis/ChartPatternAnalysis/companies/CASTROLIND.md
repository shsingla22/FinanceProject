# CASTROLIND — Castrol India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 55 sessions; pivot ₹203.40 is 6.6% above the last close ₹190.85 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs outperform.

![weekly chart with the general market](../charts/CASTROLIND.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +1.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-03-14 (12.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.50x the average day of the 10 weeks before them — lighter — week by week 0.39x → 0.62x → 0.44x (mixed), while the price went +0.6%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,472,189 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 1,368,725 | 0.39x | +0.0% |
| 2026-12-11 | 5 | 2,167,421 | 0.62x | +2.0% |
| 2026-12-15 (in progress) | 2 | 1,520,559 | 0.44x | -1.4% |
| **The 3 weeks** | 12 | 1,726,821 | **0.50x** | **+0.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹190.85 | ₹203.40 | ₹170.10 | 6.2% | ₹191.61 | ₹189.40 | 2,771,708 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-09-18 | ₹197.14 |
| top +4% | 2026-09-25 | ₹202.10 |
| 2nd base low | 2026-10-26 | ₹184.00 |
| Pivot | 2026-09-28 | ₹203.40 |
| Last close | 2026-12-15 | ₹190.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2025-12-24): the left peak is 19.7% under the year's high ₹251.95 (2025-03-06) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2025-12-24): up 24.5% from ₹162.60 (2025-01-28) to ₹202.40 (2025-12-24) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 1.5%; the stock's usual weekly range 2.5%); ranges 2.0%, 1.5%, 0.8%, 2.3%, 2.4%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 48.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 3 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-18, 2026-09-25, 2026-11-08); 1 such down week(s) (2026-10-30) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-09-18 over ₹195.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.6% over that pivot, to ₹202.10 on 2026-09-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹184.00 is 5.6% under the first base's pivot ₹195.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 55 sessions (11.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 6 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.0% down from the top, 1.0 months from the start (2026-09-25) to the low (2026-10-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 11.0 weeks, 2026-09-25 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 91 then 88 (first third = 100); -11.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 13.4% under its 52-week high (2026-10-01) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +2.9%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2025-12-24 | Breakout on 2026-09-18 over the pivot ₹195.00 on volume +316.0% vs normal; last close ₹190.85, -2.1% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs outperform |
| Flat base | 2026-08-06 | Breakout on 2026-09-18 over the pivot ₹195.00 on volume +316.0% vs normal; last close ₹190.85, -2.1% from the pivot | no | clear uptrend, prior uptrend, rs outperform |
| Base on top of base | 2026-05-04 | Breakout on 2026-08-05 over the pivot ₹188.95 on volume +1065.8% vs normal; last close ₹190.85, +1.0% from the pivot | no | clear uptrend, prior uptrend, market new lows, rs in base, rs outperform |
| Cup with handle | 2026-02-19 | Breakout on 2026-05-04 over the pivot ₹185.76 on volume +27.3% vs normal; last close ₹190.85, +2.7% from the pivot | no | clear uptrend, prior uptrend, depth, rounded, base length, shakeout, above 10wk, no wedge, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
