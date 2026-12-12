# SUNTV — Sun TV Network Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 14 sessions; pivot ₹713.85 is 12.4% above the last close ₹635.25.** Does not qualify — fails on top, second length, market new lows, consolidation, rs in base.

![weekly chart with the general market](../charts/SUNTV.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +12.9%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-04-24 (20.6 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.27x the average day of the 10 weeks before them — lighter — week by week 0.43x → 0.18x → 0.16x (falling), while the price went -8.5%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,079,585 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 899,286 | 0.43x | -7.7% |
| 2026-12-04 | 5 | 365,132 | 0.18x | +0.7% |
| 2026-12-08 (in progress) | 2 | 326,676 | 0.16x | -1.5% |
| **The 3 weeks** | 11 | 552,378 | **0.27x** | **-8.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹635.25 | ₹713.85 | ₹447.20 | 11.0% | ₹632.31 | ₹543.88 | 1,849,499 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-18 | ₹696.35 |
| top +4% | 2026-11-18 | ₹703.80 |
| 2nd base low | 2026-11-26 | ₹599.00 |
| Pivot | 2026-11-19 | ₹713.85 |
| Last close | 2026-12-08 | ₹635.25 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-04-20): the left peak is 4.4% under the year's high ₹691.40 (2025-04-15); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-04-20): up 37.6% from ₹480.20 (2026-01-23) to ₹660.70 (2026-04-20) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 4.1%; the stock's usual weekly range 6.8%); ranges 9.8%, 16.0%, 4.0%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 110.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a saucer with handle broke out on 2026-11-18 over ₹673.95 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +4.4% over that pivot, to ₹703.80 on 2026-11-18 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹599.00 is 11.1% under the first base's pivot ₹673.95 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 14 sessions (2.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.9% down from the top, 0.3 months from the start (2026-11-18) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.8 weeks, 2026-11-18 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 94 (first third = 100); -9.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.1% under its 52-week high (2026-10-09) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +25.2%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -5.7% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Saucer with handle | 2026-04-20 | Breakout on 2026-11-18 over the pivot ₹673.95 on volume +58.7% vs normal; last close ₹635.25, -5.7% from the pivot | no | saucer shallow, vs market, no wedge, handle drop |
| Base on top of base | 2026-09-30 | Breakout on 2026-11-18 over the pivot ₹673.95 on volume +58.7% vs normal; last close ₹635.25, -5.7% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, short advance |
| Flat base | 2026-06-16 | Breakout on 2026-09-29 over the pivot ₹533.00 on volume +478.7% vs normal; last close ₹635.25, +19.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, sideways, rs recovery, rs outperform |
| Double bottom | 2026-06-16 | Breakout on 2026-09-24 over the pivot ₹511.80 on volume +537.2% vs normal; last close ₹635.25, +24.1% from the pivot | no | clear uptrend, prior uptrend, depth, vs market, upper half, above 10wk, handle drop, rs in base, rs recovery, rs outperform |
| Double bottom | 2026-07-30 | Breakout on 2026-09-22 over the pivot ₹485.50 on volume +647.2% vs normal; last close ₹635.25, +30.8% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, rs recovery, rs outperform |
| Ascending base | 2026-01-01 | Breakout on 2026-04-16 over the pivot ₹629.90 on volume -51.6% vs normal; last close ₹635.25, +0.8% from the pivot | no | clear uptrend, prior uptrend, three pullbacks, market pullbacks, breakout volume, rs recovery |
| Base on top of base | 2026-02-10 | Breakout on 2026-02-27 over the pivot ₹620.60 on volume +417.5% vs normal; last close ₹635.25, +2.4% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery |
| Cup with handle | 2026-01-01 | Breakout on 2026-02-09 over the pivot ₹565.00 on volume +64.6% vs normal; last close ₹635.25, +12.4% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
