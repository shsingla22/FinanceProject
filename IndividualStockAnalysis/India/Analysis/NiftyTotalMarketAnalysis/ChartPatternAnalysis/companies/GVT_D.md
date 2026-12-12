# GVT&D — GE Vernova T&D India Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹4,518.00 is 8.7% above the last close ₹4,156.00.** Does not qualify — fails clear uptrend, flat length, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GVT_D.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock +50.1%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-06-30 (18.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.07x the average day of the 10 weeks before them — about the same — week by week 0.96x → 0.98x → 1.25x (rising), while the price went -1.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (757,782 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 725,910 | 0.96x | +0.7% |
| 2026-12-04 | 5 | 744,203 | 0.98x | +0.1% |
| 2026-12-11 | 5 | 945,314 | 1.25x | -2.6% |
| **The 3 weeks** | 14 | 810,802 | **1.07x** | **-1.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹4,156.00 | ₹5,650.00 | ₹2,523.20 | 26.4% | ₹4,127.05 | ₹4,422.98 | 798,598 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-11-25 | ₹4,025.00 |
| base high ₹4,518.00 | 2026-12-01 | ₹4,518.00 |
| Pivot | 2026-12-01 | ₹4,518.00 |
| Last close | 2026-12-11 | ₹4,156.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 21.0% under the year's high ₹5,650.00 (2026-06-23) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 76.9% from ₹2,523.20 (2026-01-21) to ₹4,464.80 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 5.7%; the stock's usual weekly range 9.5%); ranges 9.8%, 7.0%, 6.1%, 7.1%, 9.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 89.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹4,518.00 to its low ₹4,025.00 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -1.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.9% down from the top, 0.4 months from the start (2026-11-13) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 9.9% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -7.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 28.3% over 25 weeks (2026-06-19 → 2026-12-11) and has improved for 0 weeks since; still 28.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -12.2%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-08-12 | Breakout on 2026-09-08 over the pivot ₹4,549.00 on volume +349.9% vs normal; last close ₹4,156.00, -8.6% from the pivot | no | clear uptrend, flat length, consolidation, rs recovery |
| Base on top of base | 2026-05-07 | Breakout on 2026-05-27 over the pivot ₹4,962.40 on volume +71.1% vs normal; last close ₹4,156.00, -16.3% from the pivot — since fallen below the base's last low | no | second length, market new lows, consolidation |
| Cup with handle | 2026-03-06 | Breakout on 2026-04-23 over the pivot ₹4,344.00 on volume +257.6% vs normal; last close ₹4,156.00, -4.3% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, no wedge, handle drop, consolidation |
| Flat base | 2026-02-04 | Breakout on 2026-04-23 over the pivot ₹4,344.00 on volume +257.6% vs normal; last close ₹4,156.00, -4.3% from the pivot | no | flat depth, sideways |
| Base on top of base | 2025-10-03 | Breakout on 2026-02-03 over the pivot ₹3,323.80 on volume +34.0% vs normal; last close ₹4,156.00, +25.0% from the pivot | no | on top, breakout volume |
| Cup with handle | 2025-11-03 | Breakout on 2025-12-22 over the pivot ₹3,083.00 on volume +167.9% vs normal; last close ₹4,156.00, +34.8% from the pivot | no | vs market, base length, upper half, above 10wk, consolidation, rs recovery |
| Double bottom | 2025-11-03 | Breakout on 2025-12-22 over the pivot ₹3,083.00 on volume +167.9% vs normal; last close ₹4,156.00, +34.8% from the pivot | no | vs market, base length, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
