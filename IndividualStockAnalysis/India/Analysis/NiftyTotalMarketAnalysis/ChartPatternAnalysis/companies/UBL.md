# UBL — United Breweries Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 34 sessions; pivot ₹1,317.90 is 0.8% above the last close ₹1,307.50.** Does not qualify — fails clear uptrend, prior uptrend, sideways, rs recovery, rs outperform.

![weekly chart with the general market](../charts/UBL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -21.2%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2008-07-28 (18.4 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.90x the average day of the 10 weeks before them — about the same — week by week 0.28x → 1.35x → 1.31x (mixed), while the price went +2.5%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (337,479 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 94,281 | 0.28x | -0.3% |
| 2026-12-11 | 5 | 456,899 | 1.35x | +2.5% |
| 2026-12-15 (in progress) | 2 | 441,062 | 1.31x | +0.2% |
| **The 3 weeks** | 12 | 303,168 | **0.90x** | **+2.5%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,307.50 | ₹1,779.10 | ₹1,128.60 | 26.5% | ₹1,234.73 | ₹1,290.06 | 363,882 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −12% | 2026-10-30 | ₹1,155.00 |
| base high ₹1,317.90 | 2026-12-15 | ₹1,317.90 |
| Pivot | 2026-12-15 | ₹1,317.90 |
| Last close | 2026-12-15 | ₹1,307.50 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 28.6% under the year's high ₹1,844.00 (2025-10-29) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.7% from ₹1,128.60 (2026-10-26) to ₹1,317.40 (2026-10-28) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 2.9%; the stock's usual weekly range 4.8%); ranges 5.0%, 8.1%, 4.3%, 3.4%, 4.4%, 2.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-13) traded 26.5% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-10-30); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 34 sessions (6.8 weeks) from 2026-10-28 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 12.4% from the base's high ₹1,317.90 to its low ₹1,155.00 (2026-10-30) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.4% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +10.6% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.3% down from the top, 0.1 months from the start (2026-10-28) to the low (2026-10-30) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 6.8 weeks, 2026-10-28 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 101 then 104 (first third = 100); +0.2% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 34.5% over 35 weeks (2026-03-06 → 2026-11-08) and has improved for 6 weeks since; still 30.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -3.1%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +5.5% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-11-19 | Breakout on 2026-12-10 over the pivot ₹1,297.80 on volume +292.8% vs normal; last close ₹1,307.50, +0.7% from the pivot | no | clear uptrend, prior uptrend, second length, market new lows, consolidation, rs recovery, rs outperform |
| Cup with handle | 2026-10-28 | Breakout on 2026-11-19 over the pivot ₹1,246.40 on volume -17.3% vs normal; last close ₹1,307.50, +4.9% from the pivot | no | clear uptrend, prior uptrend, vs market, rounded, base length, shakeout, upper half, above 10wk, breakout volume, consolidation, rs recovery, rs outperform |
| Double bottom | 2026-10-28 | Breakout on 2026-11-19 over the pivot ₹1,246.40 on volume -17.3% vs normal; last close ₹1,307.50, +4.9% from the pivot | no | clear uptrend, prior uptrend, vs market, base length, second bottom, breakout volume, consolidation, rs recovery, rs outperform |
| Flat base | 2026-06-15 | Breakout on 2026-07-21 over the pivot ₹1,384.00 on volume +170.2% vs normal; last close ₹1,307.50, -5.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |
| Flat base | 2026-02-11 | Breakout on 2026-03-06 over the pivot ₹1,661.40 on volume +774.9% vs normal; last close ₹1,307.50, -21.3% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, flat length, consolidation, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
