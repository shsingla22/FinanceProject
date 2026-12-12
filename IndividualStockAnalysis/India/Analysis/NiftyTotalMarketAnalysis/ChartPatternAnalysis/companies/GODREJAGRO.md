# GODREJAGRO — Godrej Agrovet Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 67 sessions; pivot ₹698.40 is 19.7% above the last close ₹583.25.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GODREJAGRO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -2.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2017-10-16 (9.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.83x the average day of the 10 weeks before them — about the same — week by week 0.86x → 0.93x → 0.54x (mixed), while the price went +0.0%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (171,048 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 146,516 | 0.86x | -0.5% |
| 2026-12-04 | 5 | 159,345 | 0.93x | +1.6% |
| 2026-12-08 (in progress) | 2 | 92,672 | 0.54x | -1.0% |
| **The 3 weeks** | 11 | 142,558 | **0.83x** | **+0.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹583.25 | ₹698.40 | ₹506.10 | 16.5% | ₹596.23 | ₹593.27 | 151,497 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-08-17 | ₹597.00 |
| top +17% | 2026-09-01 | ₹695.60 |
| 2nd base low | 2026-10-30 | ₹550.35 |
| Pivot | 2026-09-24 | ₹698.40 |
| Last close | 2026-12-08 | ₹583.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-17): the left peak is 28.1% under the year's high ₹876.35 (2025-07-24) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-17): up 24.5% from ₹506.10 (2026-01-27) to ₹630.00 (2026-04-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.2%; the stock's usual weekly range 5.4%); ranges 10.7%, 5.7%, 4.4%, 5.7%, 5.7%, 1.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 10.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-28, 2026-09-04); 1 such down week(s) (2026-08-21) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-08-17 over ₹595.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +16.9% over that pivot, to ₹695.60 on 2026-09-01 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹550.35 is 7.5% under the first base's pivot ₹595.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 67 sessions (13.4 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 8 new three-month low(s) during the second base (the last on 2026-10-23) | ✅ pass |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 20.9% down from the top, 1.9 months from the start (2026-09-01) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 13.4 weeks, 2026-09-01 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 84 (first third = 100); -13.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.8% over 13 weeks (2026-09-11 → 2026-12-08) and has improved for 0 weeks since; still 18.8% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +2.8%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-04-17 | Breakout on 2026-09-01 over the pivot ₹634.45 on volume +4541.0% vs normal; last close ₹583.25, -8.1% from the pivot | no | clear uptrend, prior uptrend, on top, market new lows, rs outperform |
| Double bottom | 2026-04-17 | Breakout on 2026-08-17 over the pivot ₹595.00 on volume +246.8% vs normal; last close ₹583.25, -2.0% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, second bottom, handle length, upper half, above 10wk, heavy selling, rs in base |
| Double bottom | 2026-02-13 | Breakout on 2026-04-15 over the pivot ₹600.60 on volume -68.6% vs normal; last close ₹583.25, -2.9% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, breakout volume, rs recovery, rs outperform |
| Flat base | 2025-11-27 | Breakout on 2026-02-12 over the pivot ₹620.00 on volume +4406.5% vs normal; last close ₹583.25, -5.9% from the pivot | no | clear uptrend, prior uptrend, flat depth, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
