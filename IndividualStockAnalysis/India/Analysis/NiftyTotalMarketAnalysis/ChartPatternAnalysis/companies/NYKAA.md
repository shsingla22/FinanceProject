# NYKAA — FSN E-Commerce Ventures Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-12-08 over the pivot ₹368.85 on volume -7.6% vs normal; last close ₹376.80, +2.2% from the pivot.** Does not qualify — fails flat length, breakout volume, consolidation.

**§11:** +2.2% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/NYKAA.png)

**The market around it.** Its size segment is the Nifty Midcap 150. Over the last year: the stock +49.0%, Nifty 500 +2.9%, Nifty Midcap 150 +4.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-11-10 (5.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.18x the average day of the 10 weeks before them — about the same — week by week 1.44x → 1.16x → 0.57x (falling), while the price went +7.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (5,314,740 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 7,658,403 | 1.44x | +1.3% |
| 2026-12-11 | 5 | 6,144,161 | 1.16x | +6.0% |
| 2026-12-15 (in progress) | 2 | 3,018,508 | 0.57x | +0.1% |
| **The 3 weeks** | 12 | 6,254,153 | **1.18x** | **+7.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹376.80 | ₹384.55 | ₹232.00 | 2.0% | ₹355.29 | ₹330.59 | 5,769,430 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −5% | 2026-11-30 | ₹349.30 |
| base high ₹368.85 | 2026-12-03 | ₹368.85 |
| Pivot | 2026-12-03 | ₹368.85 |
| Breakout | 2026-12-08 | ₹370.40 |
| Last close | 2026-12-15 | ₹376.80 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 58.8% from ₹232.00 (2026-01-27) to ₹368.30 (2026-11-16) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 3.4%; the stock's usual weekly range 5.7%); ranges 4.5%, 4.7%, 5.5%, 7.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-20) traded 67.8% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-16 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 5.3% from the base's high ₹368.85 to its low ₹349.30 (2026-11-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 5.3% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.8% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +29.0% from the cup with handle pivot ₹285.60 (breakout 2026-06-18) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | -7.6% against the 50-day average on 2026-12-08 | ❌ **fail** |
| Pivot and breakout | The stock charges upward from the base. | closed ₹370.40, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 5.2% down from the top, 0.5 months from the start (2026-11-16) to the low (2026-11-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-16 to 2026-12-07 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 99 then 101 (first third = 100); -0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 6.1% under its 52-week high (2026-10-30) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-07: the stock +38.4%, the Nifty 500 +7.9% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -6.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-29 | Breakout on 2026-11-13 over the pivot ₹363.40 on volume -9.5% vs normal; last close ₹376.80, +3.7% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Double bottom | 2026-08-31 | Breakout on 2026-10-29 over the pivot ₹348.40 on volume +84.3% vs normal; last close ₹376.80, +8.2% from the pivot | no | depth, base length |
| Base on top of base | 2026-08-31 | Breakout on 2026-10-29 over the pivot ₹349.55 on volume +84.3% vs normal; last close ₹376.80, +7.8% from the pivot (the same base also meets the flat base rules) | no | on top |
| Flat base | 2026-08-05 | Breakout on 2026-08-31 over the pivot ₹348.00 on volume +5.4% vs normal; last close ₹376.80, +8.3% from the pivot | no | flat length, breakout volume, consolidation |
| Base on top of base | 2026-07-10 | Breakout on 2026-08-03 over the pivot ₹338.00 on volume -23.5% vs normal; last close ₹376.80, +11.5% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Cup with handle | 2026-02-11 | Breakout on 2026-06-18 over the pivot ₹285.60 on volume +540.5% vs normal; last close ₹376.80, +31.9% from the pivot | no | upper half, above 10wk, no wedge |
| Ascending base | 2026-01-05 | Breakout on 2026-06-18 over the pivot ₹285.60 on volume +540.5% vs normal; last close ₹376.80, +31.9% from the pivot (the same base also meets the flat base rules) | no | three pullbacks |
| Base on top of base | 2026-01-05 | Breakout on 2026-02-06 over the pivot ₹272.95 on volume +969.8% vs normal; last close ₹376.80, +38.0% from the pivot (another base of the same kind, from 2025-11-17, broke out the same day) | no | on top, consolidation |
| Double bottom | 2025-11-18 | Breakout on 2025-12-26 over the pivot ₹259.30 on volume -59.2% vs normal; last close ₹376.80, +45.3% from the pivot | no | depth, vs market, base length, second bottom, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
