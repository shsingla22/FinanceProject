# TIPSMUSIC — Tips Music Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹834.50 is 4.6% above the last close ₹797.90.** Does not qualify — fails flat length, consolidation.

![weekly chart with the general market](../charts/TIPSMUSIC.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +40.9%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-11-10 (26.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.45x the average day of the 10 weeks before them — lighter — week by week 0.48x → 0.46x → 0.40x (falling), while the price went -1.3%: **quiet — lighter volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (630,785 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 301,688 | 0.48x | -3.8% |
| 2026-12-04 | 5 | 288,603 | 0.46x | +4.5% |
| 2026-12-08 (in progress) | 2 | 251,326 | 0.40x | -1.8% |
| **The 3 weeks** | 11 | 286,583 | **0.45x** | **-1.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹797.90 | ₹834.50 | ₹481.15 | 4.4% | ₹768.74 | ₹699.43 | 612,376 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹834.50 | 2026-11-17 | ₹834.50 |
| low −11% | 2026-11-26 | ₹743.80 |
| Pivot | 2026-11-17 | ₹834.50 |
| Last close | 2026-12-08 | ₹797.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 73.4% from ₹481.15 (2026-03-30) to ₹834.50 (2026-11-17) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.6%; the stock's usual weekly range 7.7%); ranges 5.4%, 9.8%, 7.8%, 4.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 91.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 10.9% from the base's high ₹834.50 to its low ₹743.80 (2026-11-26) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 10.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +24.6% from the double bottom pivot ₹669.80 (breakout 2026-05-22) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 10.9% down from the top, 0.3 months from the start (2026-11-17) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 100 (first third = 100); -2.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.0% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +21.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.0% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-28 | Breakout on 2026-11-13 over the pivot ₹808.80 on volume +81.0% vs normal; last close ₹797.90, -1.3% from the pivot | no | second length, market new lows, consolidation, rs in base |
| Double bottom | 2026-07-20 | Breakout on 2026-10-16 over the pivot ₹722.55 on volume +1363.8% vs normal; last close ₹797.90, +10.4% from the pivot | no | vs market, second bottom |
| Base on top of base | 2026-04-24 | Breakout on 2026-10-16 over the pivot ₹741.00 on volume +1363.8% vs normal; last close ₹797.90, +7.7% from the pivot (the same base also meets the base on top of base and flat base rules) | no | clear uptrend, prior uptrend, short advance, three bottoms |
| Double bottom | 2026-04-24 | Breakout on 2026-05-22 over the pivot ₹669.80 on volume -56.1% vs normal; last close ₹797.90, +19.1% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, breakout volume, consolidation |
| Double bottom | 2025-09-29 | Breakout on 2026-04-21 over the pivot ₹595.00 on volume +72.8% vs normal; last close ₹797.90, +34.1% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, heavy selling |
| Base on top of base | 2026-02-10 | Breakout on 2026-04-21 over the pivot ₹595.00 on volume +72.8% vs normal; last close ₹797.90, +34.1% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top |
| Cup with handle | 2026-02-17 | Breakout on 2026-04-16 over the pivot ₹558.80 on volume +5.2% vs normal; last close ₹797.90, +42.8% from the pivot | no | clear uptrend, prior uptrend, base length, upper half, above 10wk, breakout volume, rs recovery |
| Double bottom | 2025-12-02 | Breakout on 2026-02-10 over the pivot ₹559.85 on volume -71.8% vs normal; last close ₹797.90, +42.5% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, breakout volume, three bottoms, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
