# ALEMBICLTD — ALEMBIC LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Double bottom: Right side of the W forming for 20 sessions; pivot ₹110.55 is 5.1% above the last close ₹105.20.** Does not qualify — fails vs market, base length, rs recovery.

![weekly chart with the general market](../charts/ALEMBICLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,058). It ranks 1,058 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +4.3%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1999-09-22 (27.2 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.32x the average day of the 10 weeks before them — lighter — week by week 0.34x → 0.33x → 0.30x (falling), while the price went -3.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,640,866 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 552,611 | 0.34x | -5.2% |
| 2026-12-04 | 5 | 533,751 | 0.33x | +1.8% |
| 2026-12-11 | 5 | 490,846 | 0.30x | +0.1% |
| **The 3 weeks** | 14 | 523,816 | **0.32x** | **-3.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹105.20 | ₹118.23 | ₹70.46 | 11.0% | ₹100.56 | ₹96.00 | 1,467,084 |

## The pattern: Double bottom

| Point | Date | Price |
|---|---|---:|
| peak ₹118.23 | 2026-11-13 | ₹118.23 |
| 1st bottom | 2026-11-27 | ₹102.71 |
| middle of the W | 2026-12-01 | ₹110.55 |
| 2nd bottom -0.2% | 2026-12-11 | ₹102.51 |
| Pivot | 2026-12-01 | ₹110.55 |
| Last close | 2026-12-11 | ₹105.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 67.8% from ₹70.46 (2026-03-30) to ₹118.23 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 6.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 19.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| W · core | The depth of a double bottom is similar to a cup's: 12–15% to upwards of 33%; 50% cuts don't work. | 13.3% from the peak ₹118.23 (2026-11-13) to the low ₹102.51 | ✅ pass |
| Base · core | A downturn more than 2.5 times the market's decline is too wide and loose. | 13.3% against the Nifty 500's 1.4% over the same weeks: 9.4x | ❌ **fail** |
| W · core | Its horizontal length is similar to a cup's: 3–6 months. | 0.9 months, 2026-11-13 to 2026-12-11 | ❌ **fail** |
| W · core | The second bottom matches the first or slightly undercuts it; one that does not may be a faulty pattern. | second bottom ₹102.51 (2026-12-11) is -0.2% against the first ₹102.71 (2026-11-27) | ✅ pass |
| W · core | The middle of the W should stop a little below the pattern's peak price. | middle ₹110.55 (2026-12-01) is 6.5% below the peak ₹118.23 | ✅ pass |
| Pivot and breakout | The pivot equals the middle of the W; with a handle, the handle's peak sets it. | no handle: the pivot is the middle of the W, ₹110.55 | ✅ pass |
| Pivot and breakout · core | Volume should be at least 40–50% above normal on the breakout (the cup's rule; the same rules apply to a W's handle). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.3% down from the top, 0.9 months from the start (2026-11-13) to the second bottom (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 13.3% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 93 (first third = 100); -9.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.9% over 8 weeks (2026-09-04 → 2026-10-30) and has improved for 6 weeks since; still 9.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +23.2%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +9.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-03 | Second base forming for 68 sessions; pivot ₹118.23 is 12.4% above the last close ₹105.20 (the same base also meets the flat base rules) | no | clear uptrend, short advance, rs recovery |
| Base on top of base | 2026-05-07 | Breakout on 2026-08-26 over the pivot ₹97.00 on volume +242.0% vs normal; last close ₹105.20, +8.5% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, on top, market new lows, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-06-18 | Breakout on 2026-08-21 over the pivot ₹92.17 on volume +90.3% vs normal; last close ₹105.20, +14.1% from the pivot | no | clear uptrend, vs market, base length, second bottom, rs recovery, rs outperform |
| Double bottom | 2026-05-07 | Breakout on 2026-06-15 over the pivot ₹88.40 on volume +47.1% vs normal; last close ₹105.20, +19.0% from the pivot | no | clear uptrend, vs market, base length, shakeout, upper half, above 10wk, rs recovery, rs outperform |
| Cup with handle | 2026-02-10 | Breakout on 2026-05-07 over the pivot ₹95.00 on volume +96.7% vs normal; last close ₹105.20, +10.7% from the pivot | no | clear uptrend, prior uptrend, rounded, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
