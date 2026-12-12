# NILKAMAL — NILKAMAL LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹2,280.00 is 21.9% above the last close ₹1,870.50.** Does not qualify — fails flat length, flat depth, sideways, consolidation, rs in base, rs recovery.

![weekly chart with the general market](../charts/NILKAMAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,040). It ranks 1,040 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +33.1%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1995-11-01 (31.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.49x the average day of the 10 weeks before them — lighter — week by week 0.47x → 0.47x → 0.60x (mixed), while the price went -11.0%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (45,435 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 21,312 | 0.47x | -7.1% |
| 2026-12-04 | 5 | 21,150 | 0.47x | +2.6% |
| 2026-12-08 (in progress) | 2 | 27,052 | 0.60x | -6.6% |
| **The 3 weeks** | 11 | 22,282 | **0.49x** | **-11.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,870.50 | ₹2,280.00 | ₹1,050.50 | 18.0% | ₹1,933.56 | ₹1,734.15 | 43,454 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,280.00 | 2026-11-16 | ₹2,280.00 |
| low −19% | 2026-12-08 | ₹1,848.80 |
| Pivot | 2026-11-16 | ₹2,280.00 |
| Last close | 2026-12-08 | ₹1,870.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 117.0% from ₹1,050.50 (2026-03-30) to ₹2,280.00 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.7%; the stock's usual weekly range 6.1%); ranges 9.6%, 9.9%, 8.3%, 8.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 56.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.9% from the base's high ₹2,280.00 to its low ₹1,848.80 (2026-12-08) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -14.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +72.7% from the double bottom pivot ₹1,320.00 (breakout 2026-07-14) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.9% down from the top, 0.7 months from the start (2026-11-16) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-16 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 91 (first third = 100); -11.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.0% over 4 weeks (2026-11-13 → 2026-12-08) and has improved for 0 weeks since; still 18.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +47.3%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-28 | Breakout on 2026-08-19 over the pivot ₹1,983.50 on volume +1093.1% vs normal; last close ₹1,870.50, -5.7% from the pivot | no | clear uptrend, flat length, flat depth, consolidation |
| Flat base | 2026-04-28 | Breakout on 2026-07-17 over the pivot ₹1,409.00 on volume +4563.8% vs normal; last close ₹1,870.50, +32.8% from the pivot | no | clear uptrend, rs recovery, rs outperform |
| Double bottom | 2026-05-14 | Breakout on 2026-07-14 over the pivot ₹1,320.00 on volume +235.1% vs normal; last close ₹1,870.50, +41.7% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, rs recovery, rs outperform |
| Flat base | 2025-12-24 | Breakout on 2026-02-05 over the pivot ₹1,474.00 on volume +1034.2% vs normal; last close ₹1,870.50, +26.9% from the pivot | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
