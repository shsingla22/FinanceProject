# MAHLIFE — MAHINDRA LIFESPACE DEVLTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹329.35 is 12.1% above the last close ₹293.85.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/MAHLIFE.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 674). Its size segment is the Nifty Microcap 250. Over the last year: the stock -28.8%, Nifty 500 +1.6%, Nifty Microcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-05-10 (26.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.85x the average day of the 10 weeks before them — heavier — week by week 1.03x → 3.91x → 0.44x (mixed), while the price went -4.7%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (227,514 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 234,670 | 1.03x | -1.8% |
| 2026-12-04 | 5 | 889,311 | 3.91x | -2.4% |
| 2026-12-11 | 5 | 100,085 | 0.44x | -0.6% |
| **The 3 weeks** | 14 | 420,404 | **1.85x** | **-4.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹293.85 | ₹419.05 | ₹286.80 | 29.9% | ₹318.59 | ₹347.95 | 307,260 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹329.35 | 2026-11-13 | ₹329.35 |
| low −12% | 2026-12-04 | ₹290.45 |
| Pivot | 2026-11-13 | ₹329.35 |
| Last close | 2026-12-11 | ₹293.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 22.9% under the year's high ₹427.05 (2025-12-01) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 14.8% from ₹286.80 (2026-03-30) to ₹329.35 (2026-11-13) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 5.3%, 5.3%, 6.2%, 6.1%, 3.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 33.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.8% from the base's high ₹329.35 to its low ₹290.45 (2026-12-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.8% down from the top, 0.7 months from the start (2026-11-13) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 11.8% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 92 (first third = 100); -11.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.1% over 51 weeks (2025-12-19 → 2026-12-11) and has improved for 0 weeks since; still 28.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -7.9%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -13.4% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
