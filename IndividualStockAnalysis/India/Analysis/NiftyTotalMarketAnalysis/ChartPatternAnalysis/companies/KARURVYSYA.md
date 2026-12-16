# KARURVYSYA — Karur Vysya Bank Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Base on top of base: Second base forming for 40 sessions; pivot ₹397.85 is 23.8% above the last close ₹321.40 (the same base also meets the base on top of base rules).** Does not qualify — fails on top, market new lows, rs in base, rs recovery.

![weekly chart with the general market](../charts/KARURVYSYA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +32.3%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2000-07-26 (26.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.87x the average day of the 10 weeks before them — heavier — week by week 1.78x → 1.93x → 1.98x (rising), while the price went -13.4%: **selling — heavier volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (3,939,421 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,994,004 | 1.78x | -11.7% |
| 2026-12-11 | 5 | 7,602,488 | 1.93x | -0.5% |
| 2026-12-15 (in progress) | 2 | 7,799,848 | 1.98x | -1.3% |
| **The 3 weeks** | 12 | 7,381,846 | **1.87x** | **-13.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹321.40 | ₹397.85 | ₹236.63 | 19.2% | ₹352.54 | ₹330.33 | 5,056,011 |

## The pattern: Base on top of base

| Point | Date | Price |
|---|---|---:|
| 1st breakout | 2026-10-19 | ₹370.05 |
| top +3% | 2026-10-19 | ₹376.25 |
| 2nd base low | 2026-12-11 | ₹311.70 |
| Pivot | 2026-11-17 | ₹397.85 |
| Last close | 2026-12-15 | ₹321.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | into the first base (2026-08-26): the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | into the first base (2026-08-26): up 77.7% from ₹201.82 (2025-09-04) to ₹358.65 (2026-08-26) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 6 (range ≤ 3.3%; the stock's usual weekly range 5.6%); ranges 6.4%, 6.3%, 5.7%, 16.2%, 12.3%, 4.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-10-30) traded 64.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 3 such down week(s) (2026-10-23, 2026-12-04, 2026-12-11) | ❌ **fail** |
| First base | A powerful stock breaks out of its base … | a flat base broke out on 2026-10-19 over ₹365.90 | ✅ pass |
| First base · core | … and advances, but cannot make the normal 20–30%. | it rose +2.8% over that pivot, to ₹376.25 on 2026-10-19 | ✅ pass |
| Second base · core | It builds a second consolidation just on top of its previous base. | the second base's low ₹311.70 is 14.8% under the first base's pivot ₹365.90 | ❌ **fail** |
| Second base · core | A back-and-forth price consolidation (SKILL: four weeks or more). | 40 sessions (8.0 weeks) | ✅ pass |
| Market · core | The general market averages keep making new lows. | the Nifty 500 made 1 new three-month low(s) during the second base (the last on 2026-10-23) | ❌ **fail** |
| Pivot and breakout · core | Breakout volume at least 40–50% above normal (the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.2% down from the top, 1.7 months from the start (2026-10-19) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-19 to 2026-12-15 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30, 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 84 (first third = 100); -15.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 18.3% over 7 weeks (2026-10-30 → 2026-12-15) and has improved for 0 weeks since; still 18.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.1%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -16.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-10-21 | Breakout on 2026-11-05 over the pivot ₹360.05 on volume +44.3% vs normal; last close ₹321.40, -10.7% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, consolidation |
| Base on top of base | 2026-08-26 | Breakout on 2026-10-19 over the pivot ₹365.90 on volume +508.5% vs normal; last close ₹321.40, -12.2% from the pivot (the same base also meets the flat base rules) | no | on top |
| Base on top of base | 2026-08-03 | Breakout on 2026-08-26 over the pivot ₹351.80 on volume -6.5% vs normal; last close ₹321.40, -8.6% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-02-25 | Breakout on 2026-07-21 over the pivot ₹322.00 on volume +2755.5% vs normal; last close ₹321.40, -0.2% from the pivot | no | handle length, upper half, above 10wk, no wedge, handle drop, rs in base |
| Flat base | 2026-05-07 | Breakout on 2026-07-21 over the pivot ₹322.00 on volume +2755.5% vs normal; last close ₹321.40, -0.2% from the pivot | no | flat depth |
| Double bottom | 2026-05-07 | Breakout on 2026-07-06 over the pivot ₹301.00 on volume +48.3% vs normal; last close ₹321.40, +6.8% from the pivot | no | vs market, base length, rs in base |
| Base on top of base | 2026-01-05 | Breakout on 2026-01-27 over the pivot ₹280.45 on volume +2370.7% vs normal; last close ₹321.40, +14.6% from the pivot | no | second length, consolidation |
| Base on top of base | 2025-10-27 | Breakout on 2025-12-26 over the pivot ₹258.50 on volume +656.0% vs normal; last close ₹321.40, +24.3% from the pivot (the same base also meets the flat base rules) | no | market new lows |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
