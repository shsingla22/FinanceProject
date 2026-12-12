# ICRA — ICRA LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 38 sessions; pivot ₹4,842.90 is 4.6% above the last close ₹4,630.70.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/ICRA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 900). It ranks 900 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -24.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2007-04-13 (19.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.92x the average day of the 10 weeks before them — about the same — week by week 0.51x → 0.63x → 2.45x (rising), while the price went +5.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (20,832 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 10,702 | 0.51x | -0.8% |
| 2026-12-04 | 5 | 13,181 | 0.63x | +3.2% |
| 2026-12-08 (in progress) | 2 | 51,010 | 2.45x | +2.9% |
| **The 3 weeks** | 11 | 19,157 | **0.92x** | **+5.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,630.70 | ₹6,500.00 | ₹4,198.20 | 28.8% | ₹4,460.31 | ₹4,827.42 | 18,522 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-11-02 | ₹4,275.10 |
| base high ₹4,842.90 | 2026-12-07 | ₹4,842.90 |
| Pivot | 2026-12-07 | ₹4,842.90 |
| Last close | 2026-12-08 | ₹4,630.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 30.1% under the year's high ₹6,620.00 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.2% from ₹4,198.20 (2026-09-30) to ₹4,625.00 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 3.0%; the stock's usual weekly range 5.0%); ranges 6.6%, 2.3%, 4.1%, 2.2%, 4.5%, 5.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 60.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 38 sessions (7.6 weeks) from 2026-10-14 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.7% from the base's high ₹4,842.90 to its low ₹4,275.10 (2026-11-02) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -0.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.6% down from the top, 0.6 months from the start (2026-10-14) to the low (2026-11-02) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 7.6 weeks, 2026-10-14 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 92 (first third = 100); -5.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 33.7% over 43 weeks (2026-02-01 → 2026-11-27) and has improved for 2 weeks since; still 30.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -9.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -2.9% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-01-07 | Breakout on 2026-01-30 over the pivot ₹6,267.00 on volume +34.1% vs normal; last close ₹4,630.70, -26.1% from the pivot | no | prior uptrend, depth, base length, breakout volume, consolidation, rs outperform |
| Double bottom | 2025-10-29 | Breakout on 2026-01-07 over the pivot ₹6,319.00 on volume +102.8% vs normal; last close ₹4,630.70, -26.7% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
