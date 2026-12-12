# LXCHEM — Laxmi Organic Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹169.35 is 7.1% above the last close ₹158.19.** Does not qualify — fails clear uptrend, flat length, rs recovery, rs outperform.

![weekly chart with the general market](../charts/LXCHEM.png)

**The market around it.** It ranks 833 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -12.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-03-25 (5.7 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.72x the average day of the 10 weeks before them — lighter — week by week 0.30x → 0.38x → 2.42x (rising), while the price went +4.8%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,204,567 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 355,880 | 0.30x | +0.1% |
| 2026-12-04 | 5 | 452,052 | 0.38x | -0.6% |
| 2026-12-08 (in progress) | 2 | 2,920,698 | 2.42x | +5.4% |
| **The 3 weeks** | 11 | 865,925 | **0.72x** | **+4.8%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹158.19 | ₹203.80 | ₹107.60 | 22.4% | ₹159.56 | ₹165.03 | 1,079,026 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹169.35 | 2026-11-05 | ₹169.35 |
| low −12% | 2026-11-23 | ₹148.35 |
| Pivot | 2026-11-05 | ₹169.35 |
| Last close | 2026-12-08 | ₹158.19 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 17.3% under the year's high ₹204.86 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 57.4% from ₹107.60 (2026-03-30) to ₹169.35 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 5.0%; the stock's usual weekly range 8.3%); ranges 9.7%, 7.0%, 6.5%, 4.6%, 5.3%, 9.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 42.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.4% from the base's high ₹169.35 to its low ₹148.35 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -9.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +3.6% from the double bottom pivot ₹163.50 (breakout 2026-06-03) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.4% down from the top, 0.6 months from the start (2026-11-05) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 12.4% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 93 (first third = 100); -7.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 24.9% over 9 weeks (2026-10-01 → 2026-12-04) and has improved for 1 weeks since; still 21.5% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +4.5%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-29 | Second base forming for 91 sessions; pivot ₹203.80 is 28.8% above the last close ₹158.19 | no | clear uptrend, short advance, on top, rs recovery, rs outperform |
| Cup with handle | 2026-07-29 | Breakout on 2026-09-23 over the pivot ₹186.00 on volume +114.6% vs normal; last close ₹158.19, -15.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, base length, upper half, above 10wk, no wedge |
| Double bottom | 2026-07-29 | Breakout on 2026-09-23 over the pivot ₹186.00 on volume +114.6% vs normal; last close ₹158.19, -15.0% from the pivot | no | clear uptrend, vs market, base length |
| Base on top of base | 2026-06-03 | Breakout on 2026-07-20 over the pivot ₹176.00 on volume +116.6% vs normal; last close ₹158.19, -10.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, on top, market new lows, consolidation, rs recovery |
| Double bottom | 2026-06-03 | Breakout on 2026-07-16 over the pivot ₹169.80 on volume -4.2% vs normal; last close ₹158.19, -6.8% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery |
| Double bottom | 2026-05-08 | Breakout on 2026-06-03 over the pivot ₹163.50 on volume +4723.4% vs normal; last close ₹158.19, -3.2% from the pivot | no | clear uptrend, vs market, base length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
