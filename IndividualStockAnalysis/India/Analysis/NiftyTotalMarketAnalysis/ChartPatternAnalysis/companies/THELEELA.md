# THELEELA — Leela Palaces Hotels & Resorts Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-11-30 over the pivot ₹706.70 on volume +91.4% vs normal; last close ₹756.85, +7.1% from the pivot.** Does not qualify — fails flat length, consolidation.

**§11:** +7.1% from the pivot, its RS line at a 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/THELEELA.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +93.1%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2025-06-02 (1.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.88x the average day of the 10 weeks before them — about the same — week by week 1.09x → 0.75x → 0.71x (falling), while the price went +9.7%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (687,434 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 746,455 | 1.09x | +0.1% |
| 2026-12-11 | 5 | 515,414 | 0.75x | +8.6% |
| 2026-12-15 (in progress) | 2 | 487,510 | 0.71x | +0.9% |
| **The 3 weeks** | 12 | 607,030 | **0.88x** | **+9.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹756.85 | ₹765.00 | ₹384.50 | 1.1% | ₹676.52 | ₹564.07 | 700,282 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹706.70 | 2026-11-05 | ₹706.70 |
| low −8% | 2026-11-11 | ₹646.80 |
| Pivot | 2026-11-05 | ₹706.70 |
| Breakout | 2026-11-30 | ₹709.85 |
| Last close | 2026-12-15 | ₹756.85 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 83.8% from ₹384.50 (2025-12-09) to ₹706.70 (2026-11-05) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 4 (range ≤ 4.2%; the stock's usual weekly range 7.0%); ranges 11.6%, 7.0%, 5.9%, 4.3% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 47.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.5% from the base's high ₹706.70 to its low ₹646.80 (2026-11-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +2.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +59.6% from the double bottom pivot ₹442.75 (breakout 2026-06-15) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +91.4% against the 50-day average on 2026-11-30 | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹709.85, +0.4% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.5% down from the top, 0.2 months from the start (2026-11-05) to the low (2026-11-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-05 to 2026-11-27 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 101 (first third = 100); -1.1% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 1.1% under its 52-week high (2026-11-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-11-27: the stock +66.5%, the Nifty 500 +4.3% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +4.1% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-10-07 | Breakout on 2026-11-02 over the pivot ₹650.40 on volume +243.8% vs normal; last close ₹756.85, +16.4% from the pivot | no | second length, consolidation |
| Base on top of base | 2026-08-21 | Breakout on 2026-10-07 over the pivot ₹589.70 on volume -2.1% vs normal; last close ₹756.85, +28.3% from the pivot (the same base also meets the flat base rules) | no | breakout volume |
| Base on top of base | 2026-06-19 | Breakout on 2026-08-19 over the pivot ₹527.00 on volume +149.3% vs normal; last close ₹756.85, +43.6% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, market new lows |
| Base on top of base | 2026-01-02 | Breakout on 2026-06-19 over the pivot ₹472.75 on volume +815.4% vs normal; last close ₹756.85, +60.1% from the pivot (the same base also meets the flat base rules) | no | prior uptrend, on top, three bottoms |
| Double bottom | 2026-01-16 | Breakout on 2026-06-15 over the pivot ₹442.75 on volume +496.7% vs normal; last close ₹756.85, +70.9% from the pivot | no | prior uptrend, handle length, upper half, above 10wk |
| Cup with handle | 2025-11-18 | Breakout on 2026-01-02 over the pivot ₹442.30 on volume +50.1% vs normal; last close ₹756.85, +71.1% from the pivot | no | prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
