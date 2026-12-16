# AYMSYNTEX — AYM SYNTEX LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹292.60 is 15.4% above the last close ₹253.60.** Does not qualify — fails clear uptrend, flat depth, rs in base, rs recovery.

![weekly chart with the general market](../charts/AYMSYNTEX.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,238). It ranks 1,238 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +55.3%, Nifty 500 +2.9%, Nifty Microcap 250 +11.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2015-08-14 (11.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.76x the average day of the 10 weeks before them — heavier — week by week 3.56x → 0.59x → 0.20x (falling), while the price went -3.5%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (92,257 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 328,442 | 3.56x | -3.4% |
| 2026-12-11 | 5 | 54,091 | 0.59x | -1.6% |
| 2026-12-15 (in progress) | 2 | 18,644 | 0.20x | +1.5% |
| **The 3 weeks** | 12 | 162,496 | **1.76x** | **-3.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹253.60 | ₹330.00 | ₹141.53 | 23.2% | ₹256.77 | ₹254.70 | 109,187 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹292.60 | 2026-12-02 | ₹292.60 |
| low −16% | 2026-12-09 | ₹246.00 |
| Pivot | 2026-12-02 | ₹292.60 |
| Last close | 2026-12-15 | ₹253.60 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 13.6% under the year's high ₹330.00 (2026-09-08) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 101.4% from ₹141.53 (2026-01-20) to ₹285.00 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 7.4%; the stock's usual weekly range 12.4%); ranges 6.9%, 9.0%, 12.1%, 15.9%, 6.0%, 3.3% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 9.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-11-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 15.9% from the base's high ₹292.60 to its low ₹246.00 (2026-12-09) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +10.5% from the double bottom pivot ₹257.99 (breakout 2026-08-17) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.7% down from the top, 1.1 months from the start (2026-11-05) to the low (2026-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -9.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 22.8% over 14 weeks (2026-09-04 → 2026-12-11) and has improved for 1 weeks since; still 21.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +14.9%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-02 | Breakout on 2026-09-02 over the pivot ₹306.90 on volume +476.9% vs normal; last close ₹253.60, -17.4% from the pivot | no | clear uptrend, on top, market new lows |
| Cup with handle | 2026-07-02 | Breakout on 2026-08-31 over the pivot ₹277.45 on volume +2991.6% vs normal; last close ₹253.60, -8.6% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, handle drop |
| Base on top of base | 2026-08-17 | Breakout on 2026-08-31 over the pivot ₹277.45 on volume +2991.6% vs normal; last close ₹253.60, -8.6% from the pivot | no | second length, market new lows, consolidation |
| Double bottom | 2026-07-02 | Breakout on 2026-08-17 over the pivot ₹257.99 on volume +4.5% vs normal; last close ₹253.60, -1.7% from the pivot | no | vs market, base length, breakout volume, consolidation |
| Base on top of base | 2026-04-23 | Breakout on 2026-07-02 over the pivot ₹260.00 on volume +542.0% vs normal; last close ₹253.60, -2.5% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, short advance, market new lows |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹215.19 on volume +859.3% vs normal; last close ₹253.60, +17.8% from the pivot | no | clear uptrend, prior uptrend, on top, rs recovery |
| Double bottom | 2026-02-19 | Breakout on 2026-04-20 over the pivot ₹199.90 on volume -6.8% vs normal; last close ₹253.60, +26.9% from the pivot | no | clear uptrend, base length, shakeout, upper half, no wedge, breakout volume, rs recovery |
| Double bottom | 2025-09-26 | Breakout on 2026-02-10 over the pivot ₹190.80 on volume +33.4% vs normal; last close ₹253.60, +32.9% from the pivot | no | clear uptrend, prior uptrend, vs market, second bottom, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
