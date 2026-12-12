# AIIL — Authum Investment & Infrastructure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 21 sessions; pivot ₹604.00 is 8.0% above the last close ₹559.10 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, market new lows.

![weekly chart with the general market](../charts/AIIL.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +7.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-04-23 (2.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹400.00 on 2026-03-09, with the Nifty 500 in a correction, and is +39.8% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.35x the average day of the 10 weeks before them — lighter — week by week 0.40x → 0.33x → 0.31x (falling), while the price went +1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (223,829 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 89,353 | 0.40x | +0.1% |
| 2026-12-04 | 5 | 74,695 | 0.33x | +0.8% |
| 2026-12-08 (in progress) | 2 | 69,129 | 0.31x | +0.3% |
| **The 3 weeks** | 11 | 79,013 | **0.35x** | **+1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹559.10 | ₹683.00 | ₹400.00 | 18.1% | ₹549.75 | ₹540.12 | 186,317 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-08 | ₹589.25 |
| top +3% | 2026-11-08 | ₹595.00 |
| 2nd base low | 2026-12-04 | ₹543.80 |
| Pivot | 2026-11-11 | ₹604.00 |
| Last close | 2026-12-08 | ₹559.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-06): the left peak is 11.0% under the year's high ₹683.00 (2026-01-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-06): up 51.9% from ₹400.00 (2026-03-09) to ₹607.70 (2026-08-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 5.3%; the stock's usual weekly range 8.8%); ranges 18.2%, 5.5%, 5.6%, 3.3%, 4.4%, 4.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 19.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-08 over ₹575.25 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.4% over that pivot, to ₹595.00 on 2026-11-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹543.80 is 5.5% under the first base's pivot ₹575.25 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.6% down from the top, 0.9 months from the start (2026-11-08) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-08 to 2026-12-08 — a square box (4–7 weeks, 8.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 93 (first third = 100); -8.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.5% over 7 weeks (2026-01-16 → 2026-03-06) and has improved for 40 weeks since; still 14.3% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +22.4%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +2.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-06 | Breakout on 2026-11-08 over the pivot ₹575.25 on volume -43.6% vs normal; last close ₹559.10, -2.8% from the pivot | no | clear uptrend, vs market, second bottom, upper half, above 10wk, no wedge, handle drop, breakout volume |
| Cup with handle | 2026-06-15 | Breakout on 2026-08-06 over the pivot ₹584.85 on volume +323.3% vs normal; last close ₹559.10, -4.4% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, no wedge, rs recovery |
| Base on top of base | 2026-06-15 | Breakout on 2026-08-06 over the pivot ₹584.85 on volume +323.3% vs normal; last close ₹559.10, -4.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, market new lows, rs recovery |
| Flat base | 2026-05-21 | Breakout on 2026-06-15 over the pivot ₹547.00 on volume +950.1% vs normal; last close ₹559.10, +2.2% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |
| Cup with handle | 2026-03-25 | Breakout on 2026-05-21 over the pivot ₹522.45 on volume -0.5% vs normal; last close ₹559.10, +7.0% from the pivot | no | clear uptrend, vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-04-28 | Breakout on 2026-05-21 over the pivot ₹522.45 on volume -0.5% vs normal; last close ₹559.10, +7.0% from the pivot | no | clear uptrend, flat length, breakout volume, consolidation, rs recovery, rs outperform |
| Cup with handle | 2025-10-13 | Breakout on 2026-01-13 over the pivot ₹640.52 on volume +588.3% vs normal; last close ₹559.10, -12.7% from the pivot — since fallen below the base's last low | no | vs market, shakeout, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
