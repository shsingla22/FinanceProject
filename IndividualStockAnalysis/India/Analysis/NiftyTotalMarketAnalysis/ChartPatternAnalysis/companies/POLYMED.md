# POLYMED — Poly Medicure Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹1,716.00 is 3.3% above the last close ₹1,661.60.** Does not qualify — fails clear uptrend, flat length, rs in base, rs recovery.

![weekly chart with the general market](../charts/POLYMED.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -13.0%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2011-12-07 (15.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.19x the average day of the 10 weeks before them — about the same — week by week 0.64x → 0.91x → 3.29x (rising), while the price went +2.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (91,290 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 58,350 | 0.64x | -2.9% |
| 2026-12-11 | 5 | 83,196 | 0.91x | -1.4% |
| 2026-12-15 (in progress) | 2 | 300,160 | 3.29x | +7.3% |
| **The 3 weeks** | 12 | 109,004 | **1.19x** | **+2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,661.60 | ₹1,919.40 | ₹1,182.00 | 13.4% | ₹1,580.33 | ₹1,625.34 | 91,016 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −11% | 2026-12-11 | ₹1,525.10 |
| base high ₹1,716.00 | 2026-12-15 | ₹1,716.00 |
| Pivot | 2026-12-15 | ₹1,716.00 |
| Last close | 2026-12-15 | ₹1,661.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 18.6% under the year's high ₹2,094.30 (2025-11-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 44.3% from ₹1,182.00 (2026-03-30) to ₹1,705.60 (2026-11-12) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 7.6%, 4.0%, 4.0%, 5.6%, 8.2%, 10.1% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 83.9% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-15); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 11.1% from the base's high ₹1,716.00 to its low ₹1,525.10 (2026-12-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.2% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.6% down from the top, 1.0 months from the start (2026-11-12) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-12 to 2026-12-15 — a square box (4–7 weeks, 10.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 96 (first third = 100); -3.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 16.2% over 11 weeks (2026-09-25 → 2026-12-11) and has improved for 1 weeks since; still 10.0% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +10.0%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-12 | Breakout on 2026-12-15 over the pivot ₹1,652.00 on volume +414.9% vs normal; last close ₹1,661.60, +0.6% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, rs in base, rs recovery, rs outperform |
| Flat base | 2026-07-03 | Breakout on 2026-08-11 over the pivot ₹1,818.90 on volume +571.5% vs normal; last close ₹1,661.60, -8.6% from the pivot | no | clear uptrend |
| Base on top of base | 2026-04-16 | Breakout on 2026-05-05 over the pivot ₹1,555.50 on volume +0.4% vs normal; last close ₹1,661.60, +6.8% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-03-04 | Breakout on 2026-04-08 over the pivot ₹1,415.00 on volume -32.3% vs normal; last close ₹1,661.60, +17.4% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
