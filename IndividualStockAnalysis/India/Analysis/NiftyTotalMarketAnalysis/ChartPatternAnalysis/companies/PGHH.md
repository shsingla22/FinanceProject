# PGHH — P&G HYGIENE & HEALTH CARE

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 40 sessions; pivot ₹7,312.00 is 8.1% above the last close ₹6,764.50.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/PGHH.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 338). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -46.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-07-07 (22.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.60x the average day of the 10 weeks before them — lighter — week by week 0.49x → 0.72x → 0.57x (mixed), while the price went -5.4%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (17,497 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 8,534 | 0.49x | -0.5% |
| 2026-12-11 | 5 | 12,685 | 0.72x | -2.4% |
| 2026-12-15 (in progress) | 2 | 9,937 | 0.57x | -2.5% |
| **The 3 weeks** | 12 | 10,497 | **0.60x** | **-5.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹6,764.50 | ₹13,156.00 | ₹6,579.00 | 48.6% | ₹6,989.35 | ₹7,895.30 | 13,481 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −9% | 2026-10-23 | ₹6,679.50 |
| base high ₹7,312.00 | 2026-11-25 | ₹7,312.00 |
| Pivot | 2026-11-25 | ₹7,312.00 |
| Last close | 2026-12-15 | ₹6,764.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.4% under the year's high ₹14,352.00 (2025-10-10) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 10.5% from ₹6,579.00 (2026-10-01) to ₹7,268.00 (2026-10-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 2.5%; the stock's usual weekly range 4.2%); ranges 5.0%, 6.8%, 3.6%, 2.9%, 5.6%, 3.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 60.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 40 sessions (8.0 weeks) from 2026-10-19 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 8.7% from the base's high ₹7,312.00 to its low ₹6,679.50 (2026-10-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.7% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +1.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.1% down from the top, 0.1 months from the start (2026-10-19) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-19 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23, 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -12.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 48.7% over 51 weeks (2025-12-26 → 2026-12-15) and has improved for 0 weeks since; still 48.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -24.8%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.8% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
