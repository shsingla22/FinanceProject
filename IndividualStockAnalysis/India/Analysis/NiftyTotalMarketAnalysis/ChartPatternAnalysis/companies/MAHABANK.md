# MAHABANK — Bank of Maharashtra

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-06-12 over the pivot ₹85.90 on volume +73.9% vs normal; last close ₹104.26, +21.4% from the pivot.** Qualifies — every core rule passes.

**§11:** +21.4% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/MAHABANK.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +82.8%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-04-12 (22.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.55x the average day of the 10 weeks before them — heavier — week by week 1.31x → 1.82x → 1.46x (mixed), while the price went +8.9%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (18,004,000 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 23,548,469 | 1.31x | +4.5% |
| 2026-12-11 | 5 | 32,779,637 | 1.82x | +7.2% |
| 2026-12-15 (in progress) | 2 | 26,265,314 | 1.46x | -2.7% |
| **The 3 weeks** | 12 | 27,847,596 | **1.55x** | **+8.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹104.26 | ₹107.56 | ₹55.51 | 3.1% | ₹92.09 | ₹86.11 | 21,157,242 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹85.90 | 2026-05-07 | ₹85.90 |
| low −11% | 2026-05-18 | ₹76.20 |
| Pivot | 2026-05-07 | ₹85.90 |
| Breakout | 2026-06-12 | ₹87.30 |
| Last close | 2026-12-15 | ₹104.26 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 80.8% from ₹47.51 (2025-05-09) to ₹85.90 (2026-05-07) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 9.3%, 6.7%, 5.3%, 4.8%, 4.9%, 11.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-05-29) traded 54.1% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 25 sessions (5.0 weeks) from 2026-05-07 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 11.3% from the base's high ₹85.90 to its low ₹76.20 (2026-05-18) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 11.3% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.7% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +26.9% from the cup with handle pivot ₹67.70 (breakout 2026-02-18) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +73.9% against the 50-day average on 2026-06-12 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹87.30, +1.6% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.3% down from the top, 0.4 months from the start (2026-05-07) to the low (2026-05-18) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.0 weeks, 2026-05-07 to 2026-06-11 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-05-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 103 (first third = 100); +3.5% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.0% under its 52-week high (2026-06-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-06-11: the stock +45.9%, the Nifty 500 -6.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-29 | Breakout on 2026-11-17 over the pivot ₹94.50 on volume +109.6% vs normal; last close ₹104.26, +10.3% from the pivot | no | on top |
| Base on top of base | 2026-08-26 | Breakout on 2026-11-11 over the pivot ₹88.12 on volume +90.3% vs normal; last close ₹104.26, +18.3% from the pivot | no | on top |
| Double bottom | 2026-06-29 | Breakout on 2026-08-26 over the pivot ₹83.10 on volume +272.9% vs normal; last close ₹104.26, +25.5% from the pivot | no | vs market, base length, shakeout, upper half, above 10wk, no wedge, rs recovery |
| Cup with handle | 2026-05-07 | Breakout on 2026-06-09 over the pivot ₹82.20 on volume +74.2% vs normal; last close ₹104.26, +26.8% from the pivot | no | depth, vs market, rounded, base length, upper half |
| Double bottom | 2026-05-07 | Breakout on 2026-06-09 over the pivot ₹82.20 on volume +74.2% vs normal; last close ₹104.26, +26.8% from the pivot | no | depth, vs market, base length |
| Base on top of base | 2026-04-21 | Breakout on 2026-05-06 over the pivot ₹82.15 on volume +36.7% vs normal; last close ₹104.26, +26.9% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-02-26 | Breakout on 2026-04-21 over the pivot ₹77.00 on volume +613.6% vs normal; last close ₹104.26, +35.4% from the pivot | no | consolidation |
| Double bottom | 2026-02-27 | Breakout on 2026-04-08 over the pivot ₹69.14 on volume +42.3% vs normal; last close ₹104.26, +50.8% from the pivot | no | base length, second bottom, consolidation |
| Cup with handle | 2026-01-14 | Breakout on 2026-02-18 over the pivot ₹67.70 on volume +62.3% vs normal; last close ₹104.26, +54.0% from the pivot | no | vs market, rounded, base length |
| Base on top of base | 2026-01-02 | Breakout on 2026-02-18 over the pivot ₹67.74 on volume +62.3% vs normal; last close ₹104.26, +53.9% from the pivot (the same base also meets the flat base rules) | yes | — |
| Base on top of base | 2025-10-15 | Breakout on 2025-12-31 over the pivot ₹61.56 on volume +128.6% vs normal; last close ₹104.26, +69.4% from the pivot (the same base also meets the ascending base and flat base rules) | no | clear uptrend, market new lows, three bottoms |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
