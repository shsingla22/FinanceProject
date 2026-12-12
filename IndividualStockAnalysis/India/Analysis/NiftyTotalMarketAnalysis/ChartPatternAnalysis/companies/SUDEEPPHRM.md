# SUDEEPPHRM — Sudeep Pharma Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-08-05 over the pivot ₹913.95 on volume +428.2% vs normal; last close ₹1,513.40, +65.6% from the pivot.** Qualifies — every core rule passes.

**§11 — the time to sell:** +65.6% above the pivot, its RS line at a 52-week high: "the time to sell is when the stock has advanced rapidly, is extended materially from its base and is showing high relative price strength".

![weekly chart with the general market](../charts/SUDEEPPHRM.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +109.2%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-11-28 (1.0 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.25x the average day of the 10 weeks before them — heavier — week by week 1.26x → 1.14x → 1.52x (mixed), while the price went +27.0%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (280,391 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 353,227 | 1.26x | +8.6% |
| 2026-12-04 | 5 | 320,101 | 1.14x | +14.3% |
| 2026-12-08 (in progress) | 2 | 424,994 | 1.52x | +2.3% |
| **The 3 weeks** | 11 | 351,218 | **1.25x** | **+27.0%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,513.40 | ₹1,540.10 | ₹524.05 | 1.7% | ₹1,197.40 | ₹1,039.52 | 299,077 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −14% | 2026-07-07 | ₹788.35 |
| base high ₹913.95 | 2026-08-03 | ₹913.95 |
| Pivot | 2026-08-03 | ₹913.95 |
| Breakout | 2026-08-05 | ₹958.95 |
| Last close | 2026-12-08 | ₹1,513.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 68.4% from ₹524.05 (2026-01-21) to ₹882.40 (2026-06-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 5.4%; the stock's usual weekly range 9.0%); ranges 9.4%, 12.9%, 9.7%, 10.0%, 7.6%, 20.7% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-07-24) traded 33.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-08-07); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-06-17 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 13.7% from the base's high ₹913.95 to its low ₹788.35 (2026-07-07) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +3.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +428.2% against the 50-day average on 2026-08-05 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹958.95, +4.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.7% down from the top, 0.7 months from the start (2026-06-17) to the low (2026-07-07) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.8 weeks, 2026-06-17 to 2026-08-04 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-06-19, 2026-07-10), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 103 (first third = 100); +1.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 2.0% under its 52-week high (2026-07-31) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-08-04: the stock +43.3%, the Nifty 500 +2.4% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-08-31 over the pivot ₹1,180.00 on volume +22.6% vs normal; last close ₹1,513.40, +28.3% from the pivot | no | short advance, second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-06-01 | Breakout on 2026-06-15 over the pivot ₹816.35 on volume +676.1% vs normal; last close ₹1,513.40, +85.4% from the pivot | no | second length, market new lows, consolidation |
| Base on top of base | 2026-04-30 | Breakout on 2026-05-29 over the pivot ₹735.00 on volume +556.4% vs normal; last close ₹1,513.40, +105.9% from the pivot (the same base also meets the flat base rules) | no | on top, second length, market new lows, consolidation |
| Flat base | 2026-02-19 | Breakout on 2026-04-30 over the pivot ₹707.00 on volume +25.6% vs normal; last close ₹1,513.40, +114.1% from the pivot | no | flat depth, breakout volume |
| Flat base | 2026-01-13 | Breakout on 2026-02-09 over the pivot ₹650.00; last close ₹1,513.40, +132.8% from the pivot | no | flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
