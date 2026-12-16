# NESCO — NESCO Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 312 sessions; pivot ₹1,323.90 is 18.6% above the last close ₹1,116.60.** Does not qualify — fails vs market, base length, middle, heavy selling, rs in base, rs outperform.

![weekly chart with the general market](../charts/NESCO.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -8.9%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-04-08 (18.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.31x the average day of the 10 weeks before them — heavier — week by week 1.73x → 1.06x → 0.88x (falling), while the price went +5.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (40,091 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 69,205 | 1.73x | +4.4% |
| 2026-12-11 | 5 | 42,625 | 1.06x | +1.7% |
| 2026-12-15 (in progress) | 2 | 35,316 | 0.88x | -0.7% |
| **The 3 weeks** | 12 | 52,482 | **1.31x** | **+5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,116.60 | ₹1,323.90 | ₹933.40 | 15.7% | ₹1,060.06 | ₹1,073.62 | 38,246 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹1,638.90 | 2025-09-11 | ₹1,638.90 |
| 1st bottom | 2026-03-30 | ₹996.00 |
| middle of the W | 2026-05-08 | ₹1,323.90 |
| 2nd bottom +0.6% | 2026-07-27 | ₹1,001.60 |
| Pivot | 2026-05-08 | ₹1,323.90 |
| Last close | 2026-12-15 | ₹1,116.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 94.5% from ₹842.60 (2025-03-03) to ₹1,638.90 (2025-09-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 3.5%, 3.2%, 3.7%, 9.9%, 3.7%, 4.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-01-16) traded 40.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-07-03, 2026-07-31, 2026-09-11, 2026-12-04); 2 such down week(s) (2026-06-12, 2026-07-10) | ✅ pass |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 39.2% from the peak ₹1,638.90 (2025-09-11) to the low ₹996.00 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 39.2% against the Nifty 500's 14.8% over the same weeks: 2.6x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 15.1 months, 2025-09-11 to 2026-12-15 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹1,001.60 (2026-07-27) is +0.6% against the first ₹996.00 (2026-03-30) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹1,323.90 (2026-05-08) is 19.2% below the peak ₹1,638.90 | ❌ **fail** |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹1,323.90 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 39.2% down from the top, 10.5 months from the start (2025-09-11) to the second bottom (2026-07-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 62.4 weeks, 2025-09-11 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2025-11-07, 2026-07-10); 0 up week(s) on such volume | ❌ **fail** |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-01-16), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 84 (first third = 100); -30.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.4% over 14 weeks (2026-05-08 → 2026-08-14) and has improved for 18 weeks since; still 18.7% under its high | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +1.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +3.4% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-08 | Second base forming for 67 sessions; pivot ₹1,151.00 is 3.1% above the last close ₹1,116.60 (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, rs in base, rs outperform |
| Cup with handle | 2026-09-08 | Breakout on 2026-12-01 over the pivot ₹1,078.00 on volume +91.8% vs normal; last close ₹1,116.60, +3.6% from the pivot | no | clear uptrend, prior uptrend, rounded, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-09-08 | Breakout on 2026-12-01 over the pivot ₹1,078.00 on volume +91.8% vs normal; last close ₹1,116.60, +3.6% from the pivot | no | clear uptrend, prior uptrend, depth, upper half, above 10wk, rs in base, rs recovery, rs outperform |
| Cup with handle | 2026-07-06 | Breakout on 2026-09-08 over the pivot ₹1,095.00 on volume +287.2% vs normal; last close ₹1,116.60, +2.0% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2026-07-06 | Breakout on 2026-09-07 over the pivot ₹1,075.30 on volume +114.8% vs normal; last close ₹1,116.60, +3.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, shakeout, upper half, above 10wk, no wedge, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
