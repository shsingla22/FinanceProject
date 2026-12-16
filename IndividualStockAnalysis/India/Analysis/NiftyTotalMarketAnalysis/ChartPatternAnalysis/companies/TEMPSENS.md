# TEMPSENS — TEMPSENS INST (INDIA) LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 33 sessions; pivot ₹582.90 is 8.0% above the last close ₹539.70.** Does not qualify — fails three pullbacks, market pullbacks.

![weekly chart with the general market](../charts/TEMPSENS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 884). It ranks 884 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -8.0%, Nifty 500 +2.9%, Nifty Microcap 250 -5.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-28 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.97x the average day of the 10 weeks before them — about the same — week by week 1.46x → 0.74x → 0.33x (falling), while the price went +12.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,672,106 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 2,434,579 | 1.46x | +8.7% |
| 2026-12-11 | 5 | 1,235,900 | 0.74x | +6.3% |
| 2026-12-15 (in progress) | 2 | 554,461 | 0.33x | -2.7% |
| **The 3 weeks** | 12 | 1,621,776 | **0.97x** | **+12.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹539.70 | ₹634.85 | ₹470.50 | 15.0% | ₹521.59 | — | 1,662,804 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-10-29 | ₹522.70 |
| −10% | 2026-11-02 | ₹470.50 |
| high 2 | 2026-11-03 | ₹568.00 |
| −16% | 2026-11-27 | ₹476.30 |
| high 3 | 2026-12-11 | ₹582.90 |
| −8% | 2026-12-15 | ₹533.50 |
| Pivot | 2026-12-11 | ₹582.90 |
| Last close | 2026-12-15 | ₹539.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 41 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 41 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 1 (range ≤ 7.4%; the stock's usual weekly range 12.4%); ranges 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 28.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 10.0% (2026-10-29 → 2026-11-02); 16.1% (2026-11-03 → 2026-11-27); 8.5% (2026-12-11 → 2026-12-15) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹470.50 → ₹476.30 → ₹533.50 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: +1.4%; +6.3%; -0.1% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | no breakout from another base in the six months before | ❌ **fail** |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 6.4 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.0% down from the top, 0.1 months from the start (2026-10-29) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.6 weeks, 2026-10-29 to 2026-12-15 — a square box (4–7 weeks, 10.0% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 100 (first third = 100); -0.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-13 | Breakout on 2026-12-10 over the pivot ₹568.00 on volume +30.3% vs normal; last close ₹539.70, -5.0% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop, breakout volume, rs in base |
| Double bottom | 2026-10-13 | Breakout on 2026-12-10 over the pivot ₹568.00 on volume +30.3% vs normal; last close ₹539.70, -5.0% from the pivot | no | vs market, base length, second bottom, breakout volume, rs in base |
| Flat base | 2026-11-03 | Breakout on 2026-12-10 over the pivot ₹568.00 on volume +30.3% vs normal; last close ₹539.70, -5.0% from the pivot | no | flat depth, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
