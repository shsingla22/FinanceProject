# HDFCBANK — HDFC Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 12 sessions; pivot ₹886.30 is 1.4% above the last close ₹874.20.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery.

![weekly chart with the general market](../charts/HDFCBANK.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -12.3%, Nifty 500 +2.9%, Nifty 100 +1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-11-08 (31.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — lighter — week by week 0.86x → 0.67x → 0.64x (falling), while the price went +2.0%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (37,963,408 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 32,726,382 | 0.86x | +0.6% |
| 2026-12-11 | 5 | 25,461,332 | 0.67x | +0.6% |
| 2026-12-15 (in progress) | 2 | 24,233,894 | 0.64x | +0.8% |
| **The 3 weeks** | 12 | 28,283,863 | **0.75x** | **+2.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹874.20 | ₹1,006.40 | ₹669.20 | 13.1% | ₹800.97 | ₹766.90 | 36,407,107 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹736.70 |
| top +19% | 2026-11-30 | ₹874.30 |
| 2nd base low | 2026-12-04 | ₹846.00 |
| Pivot | 2026-12-15 | ₹886.30 |
| Last close | 2026-12-15 | ₹874.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-22): the left peak is 26.6% under the year's high ₹1,020.50 (2025-10-23) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-22): up 9.9% from ₹681.90 (2026-09-11) to ₹749.30 (2026-09-22) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 2.4%; the stock's usual weekly range 4.0%); ranges 3.4%, 3.5%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 112.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-04 over ₹734.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +19.0% over that pivot, to ₹874.30 on 2026-11-30 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹846.00 is 15.1% above the first base's pivot ₹734.90 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 12 sessions (2.4 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 3.2% down from the top, 0.1 months from the start (2026-11-30) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.4 weeks, 2026-11-30 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 101 (first third = 100); +0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 26.6% over 35 weeks (2025-12-26 → 2026-08-28) and has improved for 16 weeks since; still 13.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +12.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.2% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-09-22 | Breakout on 2026-11-04 over the pivot ₹734.90 on volume +58.8% vs normal; last close ₹874.20, +19.0% from the pivot | no | clear uptrend, prior uptrend, depth, base length, rs in base, rs recovery, rs outperform |
| Flat base | 2026-04-16 | Breakout on 2026-07-06 over the pivot ₹820.05 on volume +72.1% vs normal; last close ₹874.20, +6.6% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Base on top of base | 2026-06-18 | Breakout on 2026-07-06 over the pivot ₹807.00 on volume +72.1% vs normal; last close ₹874.20, +8.3% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-04-16 | Breakout on 2026-06-18 over the pivot ₹790.85 on volume +7.2% vs normal; last close ₹874.20, +10.5% from the pivot | no | clear uptrend, prior uptrend, depth, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
