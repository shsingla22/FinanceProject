# DCBBANK — DCB Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 10 sessions; pivot ₹242.99 is 12.6% above the last close ₹215.75.** Does not qualify — fails second length, market new lows, consolidation.

![weekly chart with the general market](../charts/DCBBANK.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock +18.5%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-10-27 (20.1 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.43x the average day of the 10 weeks before them — heavier — week by week 1.15x → 1.51x → 1.79x (rising), while the price went -7.6%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,436,274 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,647,588 | 1.15x | -4.2% |
| 2026-12-04 | 5 | 2,172,025 | 1.51x | -5.8% |
| 2026-12-08 (in progress) | 2 | 2,565,988 | 1.79x | +2.4% |
| **The 3 weeks** | 11 | 2,052,950 | **1.43x** | **-7.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹215.75 | ₹242.99 | ₹157.95 | 11.2% | ₹213.10 | ₹200.81 | 1,615,690 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹221.37 |
| top +11% | 2026-11-25 | ₹242.99 |
| 2nd base low | 2026-12-04 | ₹202.50 |
| Pivot | 2026-11-25 | ₹242.99 |
| Last close | 2026-12-08 | ₹215.75 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-09-08): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-09-08): up 91.8% from ₹122.40 (2025-09-26) to ₹234.80 (2026-09-08) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 3 (range ≤ 4.3%; the stock's usual weekly range 7.1%); ranges 9.7%, 14.3%, 5.6% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 144.3% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 1 such down week(s) (2026-12-04) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a double bottom broke out on 2026-11-11 over ₹218.48 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +11.2% over that pivot, to ₹242.99 on 2026-11-25 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹202.50 is 7.3% under the first base's pivot ₹218.48 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 10 sessions (2.0 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 16.7% down from the top, 0.3 months from the start (2026-11-25) to the low (2026-12-04) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 2.0 weeks, 2026-11-25 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 95 (first third = 100); -4.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 10.3% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +24.8%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-09-08 | Breakout on 2026-11-23 over the pivot ₹237.22 on volume +28.9% vs normal; last close ₹215.75, -9.1% from the pivot | no | breakout volume |
| Double bottom | 2026-09-08 | Breakout on 2026-11-11 over the pivot ₹218.48 on volume +99.0% vs normal; last close ₹215.75, -1.2% from the pivot | no | vs market, base length, second bottom, rs in base |
| Flat base | 2026-04-27 | Breakout on 2026-08-25 over the pivot ₹206.00 on volume +433.3% vs normal; last close ₹215.75, +4.7% from the pivot | no | flat depth |
| Double bottom | 2026-07-27 | Breakout on 2026-08-21 over the pivot ₹196.76 on volume +726.9% vs normal; last close ₹215.75, +9.7% from the pivot | no | vs market, base length, consolidation, rs outperform |
| Cup with handle | 2026-01-29 | Breakout on 2026-02-10 over the pivot ₹198.00 on volume +56.4% vs normal; last close ₹215.75, +9.0% from the pivot | no | vs market, rounded, base length, shakeout, upper half, consolidation |
| Flat base | 2025-12-02 | Breakout on 2026-01-19 over the pivot ₹190.50 on volume -9.0% vs normal; last close ₹215.75, +13.3% from the pivot | no | breakout volume |
| Cup with handle | 2025-12-02 | Breakout on 2026-01-14 over the pivot ₹186.28 on volume +52.9% vs normal; last close ₹215.75, +15.8% from the pivot | no | vs market, base length, upper half, above 10wk |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
