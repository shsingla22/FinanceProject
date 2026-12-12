# EMCURE — Emcure Pharmaceuticals Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 21 sessions; pivot ₹2,429.90 is 9.6% above the last close ₹2,216.50 (the same base also meets the flat base rules).** Does not qualify — fails market new lows, rs in base.

![weekly chart with the general market](../charts/EMCURE.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +59.3%, Nifty 500 +2.0%, Nifty Midcap 150 +2.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2024-07-10 (2.4 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 5.27x the average day of the 10 weeks before them — heavier — week by week 0.42x → 10.75x → 1.25x (mixed), while the price went -5.2%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (258,913 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 109,736 | 0.42x | -1.2% |
| 2026-12-04 | 5 | 2,782,069 | 10.75x | -4.2% |
| 2026-12-08 (in progress) | 2 | 324,162 | 1.25x | +0.3% |
| **The 3 weeks** | 11 | 1,363,419 | **5.27x** | **-5.2%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,216.50 | ₹2,429.90 | ₹1,356.00 | 8.8% | ₹2,101.15 | ₹1,943.22 | 486,536 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-04 | ₹2,160.40 |
| top +16% | 2026-11-08 | ₹2,429.90 |
| 2nd base low | 2026-11-09 | ₹2,196.60 |
| Pivot | 2026-11-08 | ₹2,429.90 |
| Last close | 2026-12-08 | ₹2,216.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-10): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-10): up 62.5% from ₹1,260.00 (2025-09-29) to ₹2,048.00 (2026-08-10) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 25.3%, 8.4%, 3.4%, 3.8%, 9.1%, 2.6% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 17.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08, 2026-11-13); 1 such down week(s) (2026-12-04) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-04 over ₹2,100.70 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +15.7% over that pivot, to ₹2,429.90 on 2026-11-08 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹2,196.60 is 4.6% above the first base's pivot ₹2,100.70 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 21 sessions (4.2 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.6% down from the top, 0.0 months from the start (2026-11-08) to the low (2026-11-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.2 weeks, 2026-11-08 to 2026-12-08 — a square box (4–7 weeks, 9.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 1 down week(s) on 2x+ the 10-week average volume (2026-12-04); 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 93 (first third = 100); -6.0% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 8.3% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +28.9%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.8% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-07-31 | Breakout on 2026-11-04 over the pivot ₹2,100.70 on volume +606.4% vs normal; last close ₹2,216.50, +5.5% from the pivot (the same base also meets the flat base rules) | no | on top |
| Base on top of base | 2026-06-25 | Breakout on 2026-07-31 over the pivot ₹1,960.00 on volume +40.2% vs normal; last close ₹2,216.50, +13.1% from the pivot (the same base also meets the flat base rules) | no | market new lows |
| Double bottom | 2026-05-05 | Breakout on 2026-06-24 over the pivot ₹1,757.90 on volume -57.1% vs normal; last close ₹2,216.50, +26.1% from the pivot | no | depth, vs market, base length, second bottom, breakout volume |
| Base on top of base | 2026-03-27 | Breakout on 2026-04-17 over the pivot ₹1,671.80 on volume -30.7% vs normal; last close ₹2,216.50, +32.6% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-01-14 | Breakout on 2026-03-25 over the pivot ₹1,585.60 on volume +116.5% vs normal; last close ₹2,216.50, +39.8% from the pivot (the same base also meets the flat base rules) (another base of the same kind, from 2026-03-10, broke out the same day) | no | clear uptrend |
| Double bottom | 2026-01-19 | Breakout on 2026-03-10 over the pivot ₹1,565.20 on volume +254.5% vs normal; last close ₹2,216.50, +41.6% from the pivot | no | vs market, base length |
| Flat base | 2025-08-21 | Breakout on 2026-01-06 over the pivot ₹1,519.90 on volume -10.8% vs normal; last close ₹2,216.50, +45.8% from the pivot | no | clear uptrend, flat depth, breakout volume |
| Cup with handle | 2025-08-21 | Breakout on 2026-01-05 over the pivot ₹1,469.00 on volume +53.6% vs normal; last close ₹2,216.50, +50.9% from the pivot (another base of the same kind, from 2025-11-10, broke out the same day) | no | clear uptrend, vs market, rounded, upper half, above 10wk |
| Double bottom | 2025-11-10 | Breakout on 2026-01-05 over the pivot ₹1,469.00 on volume +53.6% vs normal; last close ₹2,216.50, +50.9% from the pivot | no | depth, vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
