# AVANTIFEED — Avanti Feeds Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-14 over the pivot ₹798.00 on volume +4535.4% vs normal; last close ₹843.25, +5.7% from the pivot.** Does not qualify — fails clear uptrend, prior uptrend, flat length, rs recovery, rs outperform.

**§11:** +5.7% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AVANTIFEED.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +6.1%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-04-15 (11.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹655.30 on 2026-10-30, with the Nifty 500 in a correction, and is +28.7% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 6.35x the average day of the 10 weeks before them — heavier — week by week 0.46x → 0.87x → 34.75x (rising), while the price went +18.6%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (628,204 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 289,757 | 0.46x | -2.4% |
| 2026-12-11 | 5 | 545,238 | 0.87x | +3.6% |
| 2026-12-15 (in progress) | 2 | 21,832,871 | 34.75x | +17.3% |
| **The 3 weeks** | 12 | 3,986,726 | **6.35x** | **+18.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹843.25 | ₹1,593.80 | ₹655.30 | 47.1% | ₹721.78 | ₹842.72 | 1,489,536 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹798.00 | 2026-11-12 | ₹798.00 |
| low −14% | 2026-11-25 | ₹683.15 |
| Pivot | 2026-11-12 | ₹798.00 |
| Breakout | 2026-12-14 | ₹798.70 |
| Last close | 2026-12-15 | ₹843.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 49.9% under the year's high ₹1,593.80 (2026-04-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 21.8% from ₹655.30 (2026-10-30) to ₹798.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.6%; the stock's usual weekly range 9.4%); ranges 15.8%, 6.6%, 5.7%, 4.5%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 14.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 21 sessions (4.2 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.4% from the base's high ₹798.00 to its low ₹683.15 (2026-11-25) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.5% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +4535.4% against the 50-day average on 2026-12-14 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹798.70, +0.1% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.4% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-12 to 2026-12-11 — a square box (4–7 weeks, 14.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 97 (first third = 100); -5.7% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 55.8% over 34 weeks (2026-04-10 → 2026-12-04) and has improved for 1 weeks since; still 54.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -30.5%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-01-07 | Breakout on 2026-02-03 over the pivot ₹890.00 on volume +808.6% vs normal; last close ₹843.25, -5.3% from the pivot | no | clear uptrend, flat length, flat depth, consolidation, rs recovery |
| Saucer with handle | 2025-05-29 | Breakout on 2026-01-01 over the pivot ₹875.00 on volume +72.5% vs normal; last close ₹843.25, -3.6% from the pivot | no | saucer shallow, vs market, no wedge, rs recovery |
| Base on top of base | 2025-11-21 | Breakout on 2026-01-01 over the pivot ₹875.00 on volume +72.5% vs normal; last close ₹843.25, -3.6% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2025-12-17, broke out the same day) | no | clear uptrend, market new lows, rs recovery |
| Cup with handle | 2025-11-21 | Breakout on 2025-12-17 over the pivot ₹839.00 on volume +79.5% vs normal; last close ₹843.25, +0.5% from the pivot | no | clear uptrend, depth, vs market, rounded, base length, shakeout, upper half, no wedge, consolidation, rs recovery |
| Double bottom | 2025-11-21 | Breakout on 2025-12-17 over the pivot ₹852.55 on volume +79.5% vs normal; last close ₹843.25, -1.1% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, consolidation, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
