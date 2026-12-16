# AETHER — Aether Industries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Breakout on 2026-09-25 over the pivot ₹1,717.00 on volume +505.4% vs normal; last close ₹1,889.70, +10.1% from the pivot.** Does not qualify — fails flat length, consolidation.

**§11:** +10.1% from the pivot, its RS line below its 52-week high — not extended with high RS, so no sell signal by §11.

![weekly chart with the general market](../charts/AETHER.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +122.5%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-06-03 (4.5 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.06x the average day of the 10 weeks before them — about the same — week by week 1.33x → 1.04x → 0.41x (falling), while the price went +7.3%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (403,669 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 535,398 | 1.33x | +6.3% |
| 2026-12-11 | 5 | 421,753 | 1.04x | +2.9% |
| 2026-12-15 (in progress) | 2 | 167,329 | 0.41x | -1.9% |
| **The 3 weeks** | 12 | 426,701 | **1.06x** | **+7.3%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,889.70 | ₹1,994.90 | ₹800.45 | 5.3% | ₹1,691.73 | ₹1,558.07 | 404,187 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹1,717.00 | 2026-08-28 | ₹1,717.00 |
| low −10% | 2026-09-16 | ₹1,552.70 |
| Pivot | 2026-08-28 | ₹1,717.00 |
| Breakout | 2026-09-25 | ₹1,767.00 |
| Last close | 2026-12-15 | ₹1,889.70 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 136.4% from ₹726.45 (2025-09-19) to ₹1,717.00 (2026-08-28) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 0 tight week(s) of the last 5 (range ≤ 4.0%; the stock's usual weekly range 6.7%); ranges 5.8%, 5.8%, 6.3%, 7.8%, 10.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-09-18) traded 61.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-09-25); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-08-28 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 9.6% from the base's high ₹1,717.00 to its low ₹1,552.70 (2026-09-16) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 9.6% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -2.6% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | +70.4% from the double bottom pivot ₹1,007.70 (breakout 2026-03-06) to the base's start | ✅ pass |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | +505.4% against the 50-day average on 2026-09-25 — a major breakout | ✅ pass |
| Pivot and breakout | The stock charges upward from the base. | closed ₹1,767.00, +2.9% over the pivot, in the upper half of the day's range | ✅ pass |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 9.6% down from the top, 0.6 months from the start (2026-08-28) to the low (2026-09-16) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-08-28 to 2026-09-24 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-09-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 102 then 103 (first third = 100); +1.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 0.3% under its 52-week high (2026-09-11) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-09-24: the stock +42.5%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +6.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-08-11 | Breakout on 2026-08-28 over the pivot ₹1,696.10 on volume +2.3% vs normal; last close ₹1,889.70, +11.4% from the pivot | no | second length, market new lows, breakout volume, consolidation |
| Base on top of base | 2026-07-09 | Breakout on 2026-07-31 over the pivot ₹1,538.50 on volume +509.9% vs normal; last close ₹1,889.70, +22.8% from the pivot (the same base also meets the flat base rules) | no | second length, market new lows, consolidation |
| Flat base | 2026-05-04 | Breakout on 2026-06-24 over the pivot ₹1,275.10 on volume +695.6% vs normal; last close ₹1,889.70, +48.2% from the pivot | no | flat depth |
| Cup with handle | 2026-03-24 | Breakout on 2026-05-04 over the pivot ₹1,223.40 on volume +283.2% vs normal; last close ₹1,889.70, +54.5% from the pivot | no | vs market, rounded, base length, upper half, above 10wk, rs in base |
| Base on top of base | 2026-03-24 | Breakout on 2026-05-04 over the pivot ₹1,250.00 on volume +283.2% vs normal; last close ₹1,889.70, +51.2% from the pivot (the same base also meets the flat base rules) | no | short advance, market new lows, rs in base |
| Base on top of base | 2026-02-02 | Breakout on 2026-03-20 over the pivot ₹1,083.60 on volume +465.8% vs normal; last close ₹1,889.70, +74.4% from the pivot (the same base also meets the flat base rules) | no | on top, consolidation |
| Double bottom | 2026-02-03 | Breakout on 2026-03-06 over the pivot ₹1,007.70 on volume +189.5% vs normal; last close ₹1,889.70, +87.5% from the pivot | no | vs market, base length, second bottom, consolidation |
| Base on top of base | 2026-01-06 | Breakout on 2026-02-02 over the pivot ₹1,021.75 on volume +199.8% vs normal; last close ₹1,889.70, +84.9% from the pivot (the same base also meets the flat base rules) | no | clear uptrend, prior uptrend, second length, consolidation |
| Flat base | 2025-11-21 | Breakout on 2026-01-02 over the pivot ₹931.00 on volume +173.4% vs normal; last close ₹1,889.70, +103.0% from the pivot | no | clear uptrend, prior uptrend, rs recovery |
| Cup with handle | 2025-11-21 | Breakout on 2026-01-01 over the pivot ₹887.80 on volume +38.7% vs normal; last close ₹1,889.70, +112.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, upper half, above 10wk, breakout volume, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
