# BAYERCROP — Bayer Cropscience Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 42 sessions; pivot ₹3,688.80 is 10.4% above the last close ₹3,341.40.** Does not qualify — fails clear uptrend, prior uptrend, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/BAYERCROP.png)

**The market around it.** Its size segment is the Nifty 500. Over the last year: the stock -23.9%, Nifty 500 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2010-01-08 (16.9 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.04x the average day of the 10 weeks before them — about the same — week by week 0.71x → 1.31x → 1.20x (mixed), while the price went -0.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (51,055 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 36,340 | 0.71x | +1.2% |
| 2026-12-11 | 5 | 67,052 | 1.31x | -1.4% |
| 2026-12-15 (in progress) | 2 | 61,186 | 1.20x | -0.0% |
| **The 3 weeks** | 12 | 53,278 | **1.04x** | **-0.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹3,341.40 | ₹5,063.00 | ₹3,226.10 | 34.0% | ₹3,390.07 | ₹3,842.19 | 50,794 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹3,688.80 | 2026-10-15 | ₹3,688.80 |
| low −13% | 2026-11-04 | ₹3,226.10 |
| Pivot | 2026-10-15 | ₹3,688.80 |
| Last close | 2026-12-15 | ₹3,341.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.4% under the year's high ₹5,149.90 (2025-10-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 9.6% from ₹3,366.30 (2026-10-08) to ₹3,688.80 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 2.7%; the stock's usual weekly range 4.5%); ranges 7.4%, 4.4%, 2.6%, 3.4%, 3.2%, 1.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 41.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-11-20) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 42 sessions (8.4 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.5% from the base's high ₹3,688.80 to its low ₹3,226.10 (2026-11-04) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.5% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.5% down from the top, 0.7 months from the start (2026-10-15) to the low (2026-11-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.4 weeks, 2026-10-15 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-11-20); 2 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 90 (first third = 100); -15.5% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 39.3% over 36 weeks (2026-04-02 → 2026-12-11) and has improved for 1 weeks since; still 39.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -22.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -4.5% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-02-12 | Breakout on 2026-04-15 over the pivot ₹4,966.80 on volume +8.4% vs normal; last close ₹3,341.40, -32.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, breakout volume, three bottoms, rs recovery |
| Base on top of base | 2026-03-20 | Breakout on 2026-04-08 over the pivot ₹4,790.00 on volume +6.9% vs normal; last close ₹3,341.40, -30.2% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, second length, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-02-12 | Breakout on 2026-03-20 over the pivot ₹4,639.70 on volume +444.6% vs normal; last close ₹3,341.40, -28.0% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, depth, base length, second bottom, upper half, above 10wk, rs recovery, rs outperform |
| Double bottom | 2025-10-17 | Breakout on 2026-02-09 over the pivot ₹4,619.00 on volume +15.6% vs normal; last close ₹3,341.40, -27.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, vs market, upper half, above 10wk, breakout volume, rs recovery, rs outperform |
| Flat base | 2025-12-29 | Breakout on 2026-02-09 over the pivot ₹4,619.00 on volume +15.6% vs normal; last close ₹3,341.40, -27.7% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
