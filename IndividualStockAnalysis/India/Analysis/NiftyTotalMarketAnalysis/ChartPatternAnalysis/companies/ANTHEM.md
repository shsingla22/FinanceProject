# ANTHEM — Anthem Biosciences Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Ascending base: Ascending base forming for 44 sessions; pivot ₹1,109.00 is 8.9% above the last close ₹1,018.10.** Does not qualify — fails three pullbacks, market pullbacks.

![weekly chart with the general market](../charts/ANTHEM.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +56.0%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-07-21 (1.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 4.76x the average day of the 10 weeks before them — heavier — week by week 0.64x → 1.08x → 22.22x (rising), while the price went +7.1%: **buying — heavier volume as the price rises**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (706,222 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 449,142 | 0.64x | +3.5% |
| 2026-12-04 | 5 | 762,767 | 1.08x | +5.9% |
| 2026-12-08 (in progress) | 2 | 15,688,748 | 22.22x | -2.3% |
| **The 3 weeks** | 11 | 3,362,537 | **4.76x** | **+7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,018.10 | ₹1,109.00 | ₹579.15 | 8.2% | ₹920.10 | ₹858.61 | 1,199,461 |

## The pattern: Ascending base

| Point | Date | Price |
|---|---|---:|
| high 1 | 2026-10-06 | ₹898.65 |
| −13% | 2026-10-23 | ₹783.35 |
| high 2 | 2026-11-09 | ₹989.10 |
| −8% | 2026-11-18 | ₹907.55 |
| high 3 | 2026-12-07 | ₹1,109.00 |
| −10% | 2026-12-08 | ₹1,001.40 |
| Pivot | 2026-12-07 | ₹1,109.00 |
| Last close | 2026-12-08 | ₹1,018.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.1% under the year's high ₹977.55 (2026-09-09); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 55.2% from ₹579.15 (2026-02-02) to ₹898.65 (2026-10-06) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 1 (range ≤ 3.7%; the stock's usual weekly range 6.2%); ranges 10.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 20.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-08) | ❌ **fail** |
| Ascending base · core | Three 10%–20% pullbacks. | 12.8% (2026-10-06 → 2026-10-23); 8.2% (2026-11-09 → 2026-11-18); 9.7% (2026-12-07 → 2026-12-08) | ❌ **fail** |
| Ascending base · core | Each low in price during the sell-off higher than the preceding one. | ₹783.35 → ₹907.55 → ₹1,001.40 | ✅ pass |
| Market · core | Each pullback occurs due to the general market declining at the time. | Nifty 500 over each pullback: -3.5%; +0.3%; +0.2% | ❌ **fail** |
| Ascending base | It occurs midway along a move up, after the stock has run up off an earlier base. | a base on top of base broke out on 2026-08-26, -0.6% under the first high | ✅ pass |
| Ascending base | Examples run 11 and 13 weeks (SKILL: 9–18 weeks). | 8.6 weeks | ❌ **fail** |
| Pivot and breakout · core | The buy point is as soon as the stock makes a new high after the third pullback; volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.8% down from the top, 0.6 months from the start (2026-10-06) to the low (2026-10-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.8 weeks, 2026-10-06 to 2026-12-08 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-08); 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-23), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 104 then 111 (first third = 100); +6.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 3.2% under its 52-week high (2026-12-04) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +31.7%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +10.7% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-09 | Breakout on 2026-11-30 over the pivot ₹993.95 on volume +100.7% vs normal; last close ₹1,018.10, +2.4% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Double bottom | 2026-09-09 | Breakout on 2026-11-05 over the pivot ₹898.65 on volume -14.4% vs normal; last close ₹1,018.10, +13.3% from the pivot | no | vs market, base length, second bottom, breakout volume, rs in base |
| Base on top of base | 2026-08-11 | Breakout on 2026-08-26 over the pivot ₹904.00 on volume +142.3% vs normal; last close ₹1,018.10, +12.6% from the pivot | no | clear uptrend, second length, market new lows, consolidation |
| Saucer with handle | 2025-09-18 | Breakout on 2026-08-03 over the pivot ₹825.65 on volume +24.7% vs normal; last close ₹1,018.10, +23.3% from the pivot | no | saucer shallow, vs market, handle length, above 10wk, no wedge, breakout volume, heavy selling |
| Flat base | 2026-05-15 | Breakout on 2026-08-03 over the pivot ₹825.65 on volume +24.7% vs normal; last close ₹1,018.10, +23.3% from the pivot | no | clear uptrend, breakout volume, rs in base |
| Double bottom | 2026-06-19 | Breakout on 2026-07-31 over the pivot ₹807.25 on volume +25.0% vs normal; last close ₹1,018.10, +26.1% from the pivot | no | depth, vs market, base length, breakout volume |
| Double bottom | 2026-05-15 | Breakout on 2026-07-20 over the pivot ₹785.30 on volume +111.7% vs normal; last close ₹1,018.10, +29.6% from the pivot | no | clear uptrend, depth, vs market, base length, second bottom, upper half, above 10wk, rs in base |
| Base on top of base | 2026-04-10 | Breakout on 2026-04-27 over the pivot ₹767.10 on volume -22.8% vs normal; last close ₹1,018.10, +32.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, breakout volume, consolidation, rs recovery |
| Cup with handle | 2025-12-15 | Breakout on 2026-04-09 over the pivot ₹713.95 on volume +0.6% vs normal; last close ₹1,018.10, +42.6% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, upper half, above 10wk, handle drop, breakout volume, rs recovery, rs outperform |
| Base on top of base | 2026-02-12 | Breakout on 2026-04-09 over the pivot ₹713.95 on volume +0.6% vs normal; last close ₹1,018.10, +42.6% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, on top, breakout volume, rs recovery, rs outperform |
| Cup with handle | 2026-02-26 | Breakout on 2026-03-27 over the pivot ₹679.90 on volume +44.4% vs normal; last close ₹1,018.10, +49.7% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, upper half, above 10wk, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-02-26 | Breakout on 2026-03-27 over the pivot ₹679.90 on volume +44.4% vs normal; last close ₹1,018.10, +49.7% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, consolidation, rs recovery, rs outperform |
| Flat base | 2025-12-15 | Breakout on 2026-02-12 over the pivot ₹701.00 on volume +5.2% vs normal; last close ₹1,018.10, +45.2% from the pivot | no | clear uptrend, prior uptrend, flat depth, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
