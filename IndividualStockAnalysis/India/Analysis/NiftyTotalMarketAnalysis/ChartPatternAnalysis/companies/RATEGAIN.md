# RATEGAIN — Rategain Travel Technologies Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 179 sessions; pivot ₹735.90 is 16.3% above the last close ₹632.50.** Does not qualify — fails clear uptrend, prior uptrend, higher lows, market pullbacks, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RATEGAIN.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -5.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-12-17 (5.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.30x the average day of the 10 weeks before them — heavier — week by week 0.95x → 1.87x → 0.77x (mixed), while the price went -7.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (386,513 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 365,474 | 0.95x | -10.5% |
| 2026-12-11 | 5 | 721,994 | 1.87x | +6.1% |
| 2026-12-15 (in progress) | 2 | 298,604 | 0.77x | -2.3% |
| **The 3 weeks** | 12 | 502,879 | **1.30x** | **-7.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹632.50 | ₹1,050.00 | ₹437.00 | 39.8% | ₹705.43 | ₹821.07 | 431,642 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-03-25 | ₹499.90 |
| −13% | 2026-03-30 | ₹437.00 |
| high 2 | 2026-05-11 | ₹683.45 |
| −11% | 2026-05-14 | ₹611.10 |
| high 3 | 2026-05-22 | ₹735.90 |
| −17% | 2026-12-04 | ₹607.35 |
| Pivot | 2026-05-22 | ₹735.90 |
| Last close | 2026-12-15 | ₹632.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 32.6% under the year's high ₹741.60 (2025-10-07) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.1% from ₹412.85 (2025-04-07) to ₹499.90 (2026-03-25) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.7%; the stock's usual weekly range 7.8%); ranges 10.7%, 12.7%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-04-02) traded 46.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 4 up week(s) on volume ≥ 1.5x the 10-week average (2026-04-30, 2026-05-22, 2026-08-07, 2026-12-11); 2 such down week(s) (2026-11-08, 2026-11-13) | ✅ pass |
| Ascending base · core | Three 10%–20% pullbacks. | 12.6% (2026-03-25 → 2026-03-30); 10.6% (2026-05-11 → 2026-05-14); 17.5% (2026-05-22 → 2026-12-04) | ✅ pass |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹437.00 → ₹611.10 → ₹607.35 | ❌ **fail** |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -4.4%; -0.8%; +6.2% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a double bottom broke out on 2025-11-17, -29.5% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 35.6 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.6% down from the top, 0.2 months from the start (2026-03-25) to the low (2026-03-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 35.8 weeks, 2026-03-25 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 2 down week(s) on 2x+ the 10-week average volume (2026-11-08, 2026-11-13); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-04-02), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 136 then 112 (first third = 100); +17.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.7% over 15 weeks (2026-08-21 → 2026-12-04) and has improved for 2 weeks since; still 37.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -23.3%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-01 | Breakout on 2026-04-27 over the pivot ₹590.00 on volume -47.1% vs normal; last close ₹632.50, +7.2% from the pivot | no | vs market, second bottom, middle, breakout volume, heavy selling, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
