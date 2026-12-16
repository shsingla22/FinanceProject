# MANGLMCEM — MANGALAM CEMENT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹999.00 is 5.4% above the last close ₹947.65.** Does not qualify — fails clear uptrend, flat length, rs recovery.

![weekly chart with the general market](../charts/MANGLMCEM.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,037). It ranks 1,037 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +24.8%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1996-01-03 (30.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.36x the average day of the 10 weeks before them — heavier — week by week 0.73x → 1.88x → 1.64x (mixed), while the price went +7.3%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (75,736 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 55,350 | 0.73x | +2.4% |
| 2026-12-11 | 5 | 142,585 | 1.88x | +1.9% |
| 2026-12-15 (in progress) | 2 | 124,523 | 1.64x | +2.8% |
| **The 3 weeks** | 12 | 103,227 | **1.36x** | **+7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹947.65 | ₹1,120.00 | ₹725.35 | 15.4% | ₹911.91 | ₹942.06 | 83,277 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-11-25 | ₹860.40 |
| base high ₹999.00 | 2026-12-08 | ₹999.00 |
| Pivot | 2026-12-08 | ₹999.00 |
| Last close | 2026-12-15 | ₹947.65 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 14.0% under the year's high ₹1,120.00 (2026-09-03) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 41.8% from ₹679.35 (2025-11-27) to ₹963.35 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 8.3%, 7.1%, 4.8%, 4.3%, 9.6%, 3.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 32.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-11); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.9% from the base's high ₹999.00 to its low ₹860.40 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +6.4% from the double bottom pivot ₹905.00 (breakout 2026-06-24) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.7% down from the top, 0.5 months from the start (2026-11-11) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 10.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 102 (first third = 100); +1.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.7% over 12 weeks (2026-09-04 → 2026-11-27) and has improved for 3 weeks since; still 16.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +12.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-15 | Breakout on 2026-08-21 over the pivot ₹1,023.45 on volume +509.3% vs normal; last close ₹947.65, -7.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top, market new lows, rs in base |
| Base on top of base | 2026-02-25 | Breakout on 2026-07-15 over the pivot ₹974.95 on volume +64.8% vs normal; last close ₹947.65, -2.8% from the pivot (the same base also meets the base on top of base and base on top of base and flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-04-22 | Breakout on 2026-06-24 over the pivot ₹905.00 on volume +29.8% vs normal; last close ₹947.65, +4.7% from the pivot | no | vs market, base length, second bottom, breakout volume |
| Double bottom | 2026-02-26 | Breakout on 2026-04-08 over the pivot ₹855.00 on volume +39.1% vs normal; last close ₹947.65, +10.8% from the pivot | no | base length, second bottom, breakout volume, consolidation |
| Base on top of base | 2025-09-03 | Breakout on 2026-02-17 over the pivot ₹827.20 on volume +888.2% vs normal; last close ₹947.65, +14.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
