# HDFCLIFE — HDFC Life Insurance Company Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 21 sessions; pivot ₹616.70 is 1.2% above the last close ₹609.30 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform.

![weekly chart with the general market](../charts/HDFCLIFE.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -20.1%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-11-17 (9.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.78x the average day of the 10 weeks before them — about the same — week by week 0.76x → 0.66x → 1.13x (mixed), while the price went +3.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,630,873 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,748,135 | 0.76x | -2.1% |
| 2026-12-11 | 5 | 2,409,564 | 0.66x | +2.8% |
| 2026-12-15 (in progress) | 2 | 4,099,794 | 1.13x | +2.9% |
| **The 3 weeks** | 12 | 2,832,340 | **0.78x** | **+3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹609.30 | ₹782.20 | ₹508.05 | 22.1% | ₹571.00 | ₹561.44 | 3,100,987 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹573.55 |
| top +8% | 2026-11-16 | ₹609.75 |
| 2nd base low | 2026-11-20 | ₹567.65 |
| Pivot | 2026-12-15 | ₹616.70 |
| Last close | 2026-12-15 | ₹609.30 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-22): the left peak is 28.8% under the year's high ₹796.90 (2025-09-22) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-22): up 11.5% from ₹508.70 (2026-09-10) to ₹567.40 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 7.2%, 5.9%, 6.1%, 3.3%, 4.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 87.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-11 over ₹565.85 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +7.8% over that pivot, to ₹609.75 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹567.65 is 0.3% above the first base's pivot ₹565.85 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 6.9% down from the top, 0.1 months from the start (2026-11-16) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-16 to 2026-12-15 — a square box (4–7 weeks, 6.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 103 (first third = 100); +3.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.9% over 31 weeks (2026-01-09 → 2026-08-14) and has improved for 18 weeks since; still 21.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +4.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-06-23 | Breakout on 2026-11-12 over the pivot ₹588.00 on volume +76.9% vs normal; last close ₹609.30, +3.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rs recovery, rs outperform |
| Double bottom | 2026-09-22 | Breakout on 2026-11-11 over the pivot ₹565.85 on volume -42.9% vs normal; last close ₹609.30, +7.7% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-09-22 | Breakout on 2026-11-11 over the pivot ₹571.60 on volume -42.9% vs normal; last close ₹609.30, +6.6% from the pivot | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
