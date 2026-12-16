# TORNTPOWER — Torrent Power Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 25 sessions; pivot ₹1,283.00 is 11.2% above the last close ₹1,153.50.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TORNTPOWER.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock -8.4%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-11-28 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.67x the average day of the 10 weeks before them — lighter — week by week 0.66x → 0.60x → 0.88x (mixed), while the price went +0.1%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (300,528 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 199,262 | 0.66x | +1.2% |
| 2026-12-11 | 5 | 179,692 | 0.60x | +1.5% |
| 2026-12-15 (in progress) | 2 | 265,000 | 0.88x | -2.6% |
| **The 3 weeks** | 12 | 202,064 | **0.67x** | **+0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,153.50 | ₹1,824.10 | ₹1,147.50 | 36.8% | ₹1,194.51 | ₹1,292.01 | 292,275 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,283.00 | 2026-11-09 | ₹1,283.00 |
| low −10% | 2026-11-27 | ₹1,149.00 |
| Pivot | 2026-11-09 | ₹1,283.00 |
| Last close | 2026-12-15 | ₹1,153.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.7% under the year's high ₹1,824.10 (2026-04-27) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 11.8% from ₹1,147.50 (2026-10-26) to ₹1,283.00 (2026-11-09) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.3%, 2.8%, 7.5%, 3.0%, 3.7%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 44.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 25 sessions (5.0 weeks) from 2026-11-09 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 10.4% from the base's high ₹1,283.00 to its low ₹1,149.00 (2026-11-27) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.4% down from the top, 0.6 months from the start (2026-11-09) to the low (2026-11-27) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.0 weeks, 2026-11-09 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 94 (first third = 100); -7.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 37.7% over 33 weeks (2026-04-30 → 2026-12-15) and has improved for 0 weeks since; still 37.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -17.0%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -12.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-18 | Breakout on 2026-04-20 over the pivot ₹1,605.00 on volume +109.0% vs normal; last close ₹1,153.50, -28.1% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend |
| Double bottom | 2026-02-27 | Breakout on 2026-04-17 over the pivot ₹1,523.60 on volume +41.0% vs normal; last close ₹1,153.50, -24.3% from the pivot | no | base length, consolidation |
| Saucer with handle | 2025-04-16 | Breakout on 2026-02-18 over the pivot ₹1,506.00 on volume +113.5% vs normal; last close ₹1,153.50, -23.4% from the pivot — since fallen below the base's last low | no | clear uptrend, saucer shallow, vs market, shakeout, upper half, no wedge, rs recovery |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-05 over the pivot ₹1,411.90 on volume +96.9% vs normal; last close ₹1,153.50, -18.3% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, rs recovery |
| Flat base | 2025-08-13 | Breakout on 2026-01-02 over the pivot ₹1,376.00 on volume +366.0% vs normal; last close ₹1,153.50, -16.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform |
| Base on top of base | 2025-11-03 | Breakout on 2026-01-02 over the pivot ₹1,352.50 on volume +366.0% vs normal; last close ₹1,153.50, -14.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, market new lows, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
