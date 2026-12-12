# SIMPLEXINF — SIMPLEX INFRASTRUCTURES L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 18 sessions; pivot ₹308.60 is 9.1% above the last close ₹282.80 (the same base also meets the flat base rules).** Does not qualify — fails second length, market new lows, consolidation, rs in base.

![weekly chart with the general market](../charts/SIMPLEXINF.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,182). It ranks 1,182 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock +2.8%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2004-03-09 (22.7 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.73x the average day of the 10 weeks before them — lighter — week by week 0.95x → 0.58x → 0.67x (mixed), while the price went -5.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (262,720 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 250,034 | 0.95x | -2.2% |
| 2026-12-04 | 5 | 152,455 | 0.58x | +2.8% |
| 2026-12-08 (in progress) | 2 | 174,968 | 0.67x | -6.1% |
| **The 3 weeks** | 11 | 192,032 | **0.73x** | **-5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹282.80 | ₹308.60 | ₹137.00 | 8.4% | ₹278.07 | ₹261.33 | 267,194 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-12 | ₹302.20 |
| top +4% | 2026-11-12 | ₹305.10 |
| 2nd base low | 2026-12-08 | ₹280.30 |
| Pivot | 2026-11-13 | ₹308.60 |
| Last close | 2026-12-08 | ₹282.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-19): the left peak is 7.3% under the year's high ₹318.00 (2025-11-18); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-19): up 115.1% from ₹137.00 (2026-03-30) to ₹294.65 (2026-10-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 5 (range ≤ 6.9%; the stock's usual weekly range 11.4%); ranges 12.1%, 8.5%, 5.0%, 6.4%, 8.5% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 27.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 2 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-13, 2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-12 over ₹294.65 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +3.5% over that pivot, to ₹305.10 on 2026-11-12 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹280.30 is 4.9% under the first base's pivot ₹294.65 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 18 sessions (3.6 weeks) | ❌ **fail** |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.1% down from the top, 0.9 months from the start (2026-11-12) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-13, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 93 (first third = 100); -7.7% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 7.7% under its 52-week high (2026-11-13) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +13.6%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +0.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-19 | Breakout on 2026-11-12 over the pivot ₹294.65 on volume +434.8% vs normal; last close ₹282.80, -4.0% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, second length, market new lows, consolidation |
| Flat base | 2026-08-31 | Breakout on 2026-10-19 over the pivot ₹282.59 on volume +529.8% vs normal; last close ₹282.80, +0.1% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2026-08-31 | Breakout on 2026-10-14 over the pivot ₹263.00 on volume +656.7% vs normal; last close ₹282.80, +7.5% from the pivot | no | clear uptrend, vs market, base length, upper half, above 10wk, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
