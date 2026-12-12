# KIMS — Krishna Institute of Medical Sciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 15 sessions; pivot ₹807.85 is 7.5% above the last close ₹751.20.** Does not qualify — fails second length, market new lows, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/KIMS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +6.7%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-06-28 (5.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.83x the average day of the 10 weeks before them — about the same — week by week 0.83x → 1.43x → 0.24x (mixed), while the price went -5.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (590,075 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 489,013 | 0.83x | -1.3% |
| 2026-12-04 | 5 | 843,283 | 1.43x | -2.0% |
| 2026-12-11 | 5 | 142,795 | 0.24x | -2.4% |
| **The 3 weeks** | 14 | 491,889 | **0.83x** | **-5.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹751.20 | ₹858.00 | ₹575.80 | 12.4% | ₹732.45 | ₹770.84 | 560,221 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-16 | ₹763.35 |
| top +7% | 2026-11-20 | ₹801.50 |
| 2nd base low | 2026-12-10 | ₹745.55 |
| Pivot | 2026-11-25 | ₹807.85 |
| Last close | 2026-12-11 | ₹751.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-14): the left peak is 3.5% under the year's high ₹858.00 (2026-07-06); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-14): up 43.8% from ₹575.80 (2026-01-27) to ₹827.95 (2026-08-14) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 9.9%, 4.5%, 5.7%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-11-16 over ₹746.80 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.3% over that pivot, to ₹801.50 on 2026-11-20 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹745.55 is 0.2% under the first base's pivot ₹746.80 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 15 sessions (3.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.0% down from the top, 0.7 months from the start (2026-11-20) to the low (2026-12-10) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-20 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 94 (first third = 100); -6.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 15.8% over 19 weeks (2026-07-03 → 2026-11-13) and has improved for 4 weeks since; still 15.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -1.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-08-14 | Breakout on 2026-11-16 over the pivot ₹746.80 on volume +101.2% vs normal; last close ₹751.20, +0.6% from the pivot | no | rounded, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Base on top of base | 2026-06-08 | Breakout on 2026-07-03 over the pivot ₹846.00 on volume -19.9% vs normal; last close ₹751.20, -11.2% from the pivot — since fallen below the base's last low | no | clear uptrend, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-05-11 | Breakout on 2026-06-08 over the pivot ₹797.00 on volume +219.9% vs normal; last close ₹751.20, -5.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Base on top of base | 2026-02-26 | Breakout on 2026-05-11 over the pivot ₹757.50 on volume +670.4% vs normal; last close ₹751.20, -0.8% from the pivot (the same base also meets the flat base rules) | no | rs in base, rs recovery |
| Cup with handle | 2026-02-26 | Breakout on 2026-05-06 over the pivot ₹691.90 on volume +137.1% vs normal; last close ₹751.20, +8.6% from the pivot | no | clear uptrend, base length, upper half, above 10wk, no wedge, rs in base, rs recovery, rs outperform |
| Double bottom | 2025-12-04 | Breakout on 2026-02-11 over the pivot ₹667.15 on volume +48.5% vs normal; last close ₹751.20, +12.6% from the pivot (another base of the same kind, from 2025-10-29, broke out the same day) | no | clear uptrend, vs market, base length, rs recovery, rs outperform |
| Flat base | 2026-01-06 | Breakout on 2026-02-11 over the pivot ₹675.80 on volume +48.5% vs normal; last close ₹751.20, +11.2% from the pivot | no | clear uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
