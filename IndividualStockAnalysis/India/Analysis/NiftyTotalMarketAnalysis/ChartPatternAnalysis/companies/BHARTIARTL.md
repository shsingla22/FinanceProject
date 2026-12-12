# BHARTIARTL — Bharti Airtel Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 19 sessions; pivot ₹2,172.90 is 7.4% above the last close ₹2,024.00.** Does not qualify — fails clear uptrend, prior uptrend, second length, market new lows, consolidation, rs in base.

![weekly chart with the general market](../charts/BHARTIARTL.png)

**The market around it.** Its size segment is the Nifty 100. Over the last year: the stock -4.0%, Nifty 500 +1.6%, Nifty 100 +0.4%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2002-02-15 (24.8 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.75x the average day of the 10 weeks before them — about the same — week by week 0.60x → 0.93x → 0.71x (mixed), while the price went -6.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (8,783,014 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 5,239,090 | 0.60x | -4.3% |
| 2026-12-04 | 5 | 8,129,436 | 0.93x | -0.9% |
| 2026-12-11 | 5 | 6,226,545 | 0.71x | -1.2% |
| **The 3 weeks** | 14 | 6,624,019 | **0.75x** | **-6.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹2,024.00 | ₹2,172.90 | ₹1,726.30 | 6.9% | ₹2,007.00 | ₹1,921.12 | 8,664,303 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-27 | ₹1,978.80 |
| top +13% | 2026-11-16 | ₹2,172.30 |
| 2nd base low | 2026-12-11 | ₹1,980.70 |
| Pivot | 2026-11-23 | ₹2,172.90 |
| Last close | 2026-12-11 | ₹2,024.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-05): the left peak is 6.6% under the year's high ₹2,174.50 (2025-11-21); the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-05): up 16.7% from ₹1,740.50 (2026-05-13) to ₹2,031.00 (2026-08-05) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 2.5%; the stock's usual weekly range 4.1%); ranges 2.3%, 5.6%, 6.5%, 4.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 99.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-08); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a cup with handle broke out on 2026-10-27 over ₹1,929.60 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +12.6% over that pivot, to ₹2,172.30 on 2026-11-16 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹1,980.70 is 2.6% above the first base's pivot ₹1,929.60 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 19 sessions (3.8 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.8% down from the top, 0.8 months from the start (2026-11-16) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-16 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 95 (first third = 100); -6.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.3% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock +13.5%, the Nifty 500 +9.6% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -7.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2025-11-21 | Breakout on 2026-11-03 over the pivot ₹2,031.00 on volume +153.2% vs normal; last close ₹2,024.00, -0.3% from the pivot (another base of the same kind, from 2026-08-05, broke out the same day) | no | base length |
| Base on top of base | 2026-07-31 | Breakout on 2026-11-03 over the pivot ₹2,031.00 on volume +153.2% vs normal; last close ₹2,024.00, -0.3% from the pivot (the same base also meets the ascending base and flat base rules) | no | on top |
| Cup with handle | 2026-08-05 | Breakout on 2026-10-27 over the pivot ₹1,929.60 on volume +71.7% vs normal; last close ₹2,024.00, +4.9% from the pivot | no | clear uptrend, prior uptrend, rounded, base length, shakeout, upper half, no wedge |
| Double bottom | 2025-12-23 | Breakout on 2026-07-31 over the pivot ₹1,966.00 on volume -15.5% vs normal; last close ₹2,024.00, +3.0% from the pivot | no | base length, second bottom, upper half, no wedge, breakout volume, rs in base, rs outperform |
| Base on top of base | 2026-05-18 | Breakout on 2026-07-31 over the pivot ₹1,966.00 on volume -15.5% vs normal; last close ₹2,024.00, +3.0% from the pivot (the same base also meets the flat base rules) | no | market new lows, breakout volume, rs outperform |
| Double bottom | 2026-02-10 | Breakout on 2026-05-18 over the pivot ₹1,929.10 on volume +29.1% vs normal; last close ₹2,024.00, +4.9% from the pivot | no | second bottom, breakout volume, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
