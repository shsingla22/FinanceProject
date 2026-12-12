# RATNAMANI — Ratnamani Metals & Tubes Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 17 sessions; pivot ₹2,560.00 is 12.6% above the last close ₹2,274.50.** Does not qualify — fails clear uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/RATNAMANI.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -4.5%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-05-09 (20.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.00x the average day of the 10 weeks before them — about the same — week by week 1.01x → 1.23x → 0.43x (mixed), while the price went -3.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (30,286 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 30,456 | 1.01x | -2.7% |
| 2026-12-04 | 5 | 37,216 | 1.23x | -2.2% |
| 2026-12-08 (in progress) | 2 | 12,876 | 0.43x | +1.2% |
| **The 3 weeks** | 11 | 30,332 | **1.00x** | **-3.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,274.50 | ₹3,345.00 | ₹1,936.50 | 32.0% | ₹2,375.52 | ₹2,511.27 | 28,397 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹2,560.00 | 2026-11-13 | ₹2,560.00 |
| low −13% | 2026-12-01 | ₹2,222.30 |
| Pivot | 2026-11-13 | ₹2,560.00 |
| Last close | 2026-12-08 | ₹2,274.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 23.5% under the year's high ₹3,345.00 (2026-05-11) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 32.2% from ₹1,936.50 (2026-02-11) to ₹2,560.00 (2026-11-13) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 7.2%, 6.6%, 7.3%, 3.6%, 2.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 26.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 17 sessions (3.4 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.2% from the base's high ₹2,560.00 to its low ₹2,222.30 (2026-12-01) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.2% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.9% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.2% down from the top, 0.6 months from the start (2026-11-13) to the low (2026-12-01) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.4 weeks, 2026-11-13 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 93 then 92 (first third = 100); -10.6% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.4% over 11 weeks (2026-09-18 → 2026-12-04) and has improved for 1 weeks since; still 25.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -10.9%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-10-27 | Breakout on 2026-04-24 over the pivot ₹2,582.00 on volume +28.0% vs normal; last close ₹2,274.50, -11.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, handle length, upper half, above 10wk, handle drop, breakout volume, rs recovery |
| Base on top of base | 2026-02-23 | Breakout on 2026-04-24 over the pivot ₹2,582.00 on volume +28.0% vs normal; last close ₹2,274.50, -11.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume, rs recovery |
| Double bottom | 2026-02-23 | Breakout on 2026-04-17 over the pivot ₹2,460.00 on volume -62.1% vs normal; last close ₹2,274.50, -7.5% from the pivot | no | clear uptrend, base length, breakout volume, consolidation, rs recovery |
| Double bottom | 2025-10-27 | Breakout on 2026-02-18 over the pivot ₹2,399.90 on volume +2267.1% vs normal; last close ₹2,274.50, -5.2% from the pivot | no | clear uptrend, prior uptrend, vs market, rs in base, rs recovery, rs outperform |
| Ascending base | 2025-12-12 | Breakout on 2026-02-18 over the pivot ₹2,467.00 on volume +2267.1% vs normal; last close ₹2,274.50, -7.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, higher lows, market pullbacks, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
