# ANANDRATHI — Anand Rathi Wealth Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 28 sessions; pivot ₹2,478.40 is 2.7% above the last close ₹2,414.40.** Does not qualify — fails market new lows.

![weekly chart with the general market](../charts/ANANDRATHI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +68.4%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-12-14 (5.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.54x the average day of the 10 weeks before them — lighter — week by week 0.52x → 0.48x → 0.73x (mixed), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (445,294 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 232,110 | 0.52x | +1.0% |
| 2026-12-11 | 5 | 213,515 | 0.48x | +0.2% |
| 2026-12-15 (in progress) | 2 | 325,374 | 0.73x | -1.0% |
| **The 3 weeks** | 12 | 239,906 | **0.54x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,414.40 | ₹2,478.40 | ₹1,353.85 | 2.6% | ₹2,347.83 | ₹2,151.20 | 387,696 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-05 | ₹2,370.00 |
| top +3% | 2026-11-05 | ₹2,388.00 |
| 2nd base low | 2026-11-18 | ₹2,344.30 |
| Pivot | 2026-12-01 | ₹2,478.40 |
| Last close | 2026-12-15 | ₹2,414.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-13): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-13): up 75.6% from ₹1,270.00 (2025-08-08) to ₹2,230.00 (2026-08-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 5 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.9%); ranges 2.3%, 2.3%, 4.0%, 2.9%, 2.3%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 63.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-05 over ₹2,309.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.4% over that pivot, to ₹2,388.00 on 2026-11-05 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,344.30 is 1.5% above the first base's pivot ₹2,309.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 28 sessions (5.6 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 1.8% down from the top, 0.4 months from the start (2026-11-05) to the low (2026-11-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — a square box (4–7 weeks, 1.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 100 (first third = 100); -1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 4.4% under its 52-week high (2026-10-23) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +35.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-12 | Breakout on 2026-11-05 over the pivot ₹2,309.00 on volume +93.4% vs normal; last close ₹2,414.40, +4.6% from the pivot (the same base also meets the flat base rules) | no | heavy selling |
| Base on top of base | 2026-07-10 | Breakout on 2026-08-12 over the pivot ₹2,176.20 on volume +21.9% vs normal; last close ₹2,414.40, +10.9% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume |
| Base on top of base | 2026-04-15 | Breakout on 2026-06-22 over the pivot ₹1,887.00 on volume +58.2% vs normal; last close ₹2,414.40, +27.9% from the pivot (the same base also meets the flat base rules) | no | market new lows, three bottoms |
| Base on top of base | 2025-10-14 | Breakout on 2026-04-08 over the pivot ₹1,664.25 on volume +118.2% vs normal; last close ₹2,414.40, +45.1% from the pivot (the same base also meets the flat base rules) | no | on top |
| Cup with handle | 2026-01-13 | Breakout on 2026-04-06 over the pivot ₹1,620.50 on volume +67.9% vs normal; last close ₹2,414.40, +49.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk |
| Double bottom | 2025-10-14 | Breakout on 2026-04-06 over the pivot ₹1,620.50 on volume +67.9% vs normal; last close ₹2,414.40, +49.0% from the pivot | no | vs market, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
