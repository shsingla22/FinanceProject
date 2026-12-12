# TORNTPOWER — Torrent Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹1,283.00 is 8.3% above the last close ₹1,184.20.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TORNTPOWER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -8.2%, Nifty 500 +1.6%, Nifty Midcap 150 +2.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-11-28 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.81x the average day of the 10 weeks before them — about the same — week by week 1.26x → 0.66x → 0.60x (falling), while the price went -3.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (300,884 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 378,273 | 1.26x | -6.0% |
| 2026-12-04 | 5 | 199,262 | 0.66x | +1.2% |
| 2026-12-11 | 5 | 179,692 | 0.60x | +1.5% |
| **The 3 weeks** | 14 | 243,419 | **0.81x** | **-3.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,184.20 | ₹1,824.10 | ₹1,147.50 | 35.1% | ₹1,198.02 | ₹1,303.51 | 290,847 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,283.00 | 2026-11-09 | ₹1,283.00 |
| low −10% | 2026-11-27 | ₹1,149.00 |
| Pivot | 2026-11-09 | ₹1,283.00 |
| Last close | 2026-12-11 | ₹1,184.20 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.7% under the year's high ₹1,824.10 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹1,147.50 (2026-10-26) to ₹1,283.00 (2026-11-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.3%, 2.8%, 7.5%, 3.0%, 3.7% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 68.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-09 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.4% from the base's high ₹1,283.00 to its low ₹1,149.00 (2026-11-27) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.4% down from the top, 0.6 months from the start (2026-11-09) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-09 to 2026-12-11 — a square box (4–7 weeks, 10.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 96 (first third = 100); -5.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.1% over 30 weeks (2026-04-30 → 2026-11-27) and has improved for 2 weeks since; still 36.1% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -14.0%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-18 | Breakout on 2026-04-20 over the pivot ₹1,605.00 on volume +109.0% vs normal; last close ₹1,184.20, -26.2% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-02-27 | Breakout on 2026-04-17 over the pivot ₹1,523.60 on volume +41.0% vs normal; last close ₹1,184.20, -22.3% from the pivot | no | base length, consolidation |
| Saucer with handle | 2025-04-16 | Breakout on 2026-02-18 over the pivot ₹1,506.00 on volume +113.5% vs normal; last close ₹1,184.20, -21.4% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, shakeout, upper half, no wedge, rs recovery |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-05 over the pivot ₹1,411.90 on volume +96.9% vs normal; last close ₹1,184.20, -16.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Flat base | 2025-08-13 | Breakout on 2026-01-02 over the pivot ₹1,376.00 on volume +366.0% vs normal; last close ₹1,184.20, -13.9% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-11-03 | Breakout on 2026-01-02 over the pivot ₹1,352.50 on volume +366.0% vs normal; last close ₹1,184.20, -12.4% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
