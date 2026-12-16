# LTFOODS — LT Foods Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 24 sessions; pivot ₹461.35 is 6.9% above the last close ₹431.55 (the same base also meets the flat base rules).** Does not qualify — fails clear uptrend, prior uptrend, market new lows.

![weekly chart with the general market](../charts/LTFOODS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +10.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2006-12-18 (20.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.40x the average day of the 10 weeks before them — lighter — week by week 0.28x → 0.35x → 0.86x (rising), while the price went +2.5%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,085,853 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 299,161 | 0.28x | -3.8% |
| 2026-12-11 | 5 | 376,494 | 0.35x | +2.7% |
| 2026-12-15 (in progress) | 2 | 933,064 | 0.86x | +3.7% |
| **The 3 weeks** | 12 | 437,033 | **0.40x** | **+2.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹431.55 | ₹490.70 | ₹333.15 | 12.0% | ₹413.18 | ₹408.17 | 1,046,956 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-11-11 | ₹430.90 |
| top +1% | 2026-11-11 | ₹432.60 |
| 2nd base low | 2026-12-03 | ₹400.05 |
| Pivot | 2026-11-19 | ₹461.35 |
| Last close | 2026-12-15 | ₹431.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-10-14): the left peak is 13.0% under the year's high ₹490.70 (2026-08-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-10-14): up 28.2% from ₹333.15 (2026-01-20) to ₹427.00 (2026-10-14) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 4.0%; the stock's usual weekly range 6.6%); ranges 5.1%, 10.8%, 4.2%, 5.7%, 4.5%, 6.1% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 21.4% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-20); 0 such down week(s) | ✅ pass |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-11-11 over ₹427.00 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +1.3% over that pivot, to ₹432.60 on 2026-11-11 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹400.05 is 6.3% under the first base's pivot ₹427.00 | ✅ pass |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 24 sessions (4.8 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 0 new three-month low(s) during the second base | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.5% down from the top, 0.7 months from the start (2026-11-11) to the low (2026-12-03) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — a square box (4–7 weeks, 7.5% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 98 (first third = 100); -0.3% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.9% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +13.2%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-10-14 | Breakout on 2026-11-11 over the pivot ₹427.00 on volume +6.1% vs normal; last close ₹431.55, +1.1% from the pivot | no | clear uptrend, prior uptrend, flat length, flat depth, breakout volume, consolidation, rs outperform |
| Double bottom | 2026-03-06 | Breakout on 2026-08-24 over the pivot ₹439.90 on volume +5677.9% vs normal; last close ₹431.55, -1.9% from the pivot | no | clear uptrend, vs market, second bottom |
| Flat base | 2026-05-04 | Breakout on 2026-08-24 over the pivot ₹439.90 on volume +5677.9% vs normal; last close ₹431.55, -1.9% from the pivot | no | clear uptrend, flat depth |
| Double bottom | 2025-09-19 | Breakout on 2026-02-13 over the pivot ₹433.75 on volume +49.2% vs normal; last close ₹431.55, -0.5% from the pivot | no | vs market, second bottom, rs in base, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
