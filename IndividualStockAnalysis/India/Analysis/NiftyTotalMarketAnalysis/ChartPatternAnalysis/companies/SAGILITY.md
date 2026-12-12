# SAGILITY — Sagility Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 68 sessions; pivot ₹47.49 is 1.3% above the last close ₹46.89 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, rs in base.

![weekly chart with the general market](../charts/SAGILITY.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.9%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-11-12 (2.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹35.83 on 2026-03-23, with the Nifty 500 in a correction, and is +30.9% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.66x the average day of the 10 weeks before them — lighter — week by week 0.78x → 0.40x → 1.08x (mixed), while the price went +3.6%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (40,423,669 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 31,453,568 | 0.78x | +3.0% |
| 2026-12-04 | 5 | 16,327,030 | 0.40x | -3.2% |
| 2026-12-08 (in progress) | 2 | 43,647,495 | 1.08x | +4.0% |
| **The 3 weeks** | 11 | 26,794,947 | **0.66x** | **+3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹46.89 | ₹54.30 | ₹35.83 | 13.7% | ₹44.72 | ₹43.34 | 41,549,838 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-28 | ₹46.34 |
| top +3% | 2026-08-31 | ₹47.49 |
| 2nd base low | 2026-10-30 | ₹41.75 |
| Pivot | 2026-08-31 | ₹47.49 |
| Last close | 2026-12-08 | ₹46.89 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-07-30): the left peak is 20.1% under the year's high ₹57.89 (2025-10-30) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-07-30): up 29.1% from ₹35.83 (2026-03-23) to ₹46.24 (2026-07-30) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 5.4%, 4.3%, 6.6%, 3.9%, 7.7%, 5.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-01) traded 29.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28); 2 such down week(s) (2026-10-23, 2026-10-30) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-08-28 over ₹46.24 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.7% over that pivot, to ₹47.49 on 2026-08-31 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹41.75 is 9.7% under the first base's pivot ₹46.24 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 68 sessions (13.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.1% down from the top, 2.0 months from the start (2026-08-31) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.6 weeks, 2026-08-31 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-10-30); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-01, 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 95 (first third = 100); -4.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.0% over 21 weeks (2026-01-23 → 2026-06-19) and has improved for 25 weeks since; still 15.2% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +20.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-31 | Breakout on 2026-12-08 over the pivot ₹46.70 on volume -56.2% vs normal; last close ₹46.89, +0.4% from the pivot | no | clear uptrend, depth, breakout volume, three bottoms, rs in base |
| Base on top of base | 2026-11-23 | Second base forming for 11 sessions; pivot ₹47.31 is 0.9% above the last close ₹46.89 | no | clear uptrend, second length, market new lows, consolidation |
| Double bottom | 2026-10-23 | Breakout on 2026-11-20 over the pivot ₹45.16 on volume +13.5% vs normal; last close ₹46.89, +3.8% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-07-30 | Breakout on 2026-08-28 over the pivot ₹46.24 on volume +133.8% vs normal; last close ₹46.89, +1.4% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |
| Base on top of base | 2026-05-08 | Breakout on 2026-07-30 over the pivot ₹45.40 on volume +143.6% vs normal; last close ₹46.89, +3.3% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs recovery, rs outperform |
| Base on top of base | 2026-07-10 | Breakout on 2026-07-27 over the pivot ₹42.99 on volume +500.1% vs normal; last close ₹46.89, +9.1% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-05-11 | Breakout on 2026-07-10 over the pivot ₹42.30 on volume +142.2% vs normal; last close ₹46.89, +10.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, shakeout, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-08 | Breakout on 2026-05-08 over the pivot ₹43.78 on volume +59.6% vs normal; last close ₹46.89, +7.1% from the pivot | no | clear uptrend, prior uptrend, flat length, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
