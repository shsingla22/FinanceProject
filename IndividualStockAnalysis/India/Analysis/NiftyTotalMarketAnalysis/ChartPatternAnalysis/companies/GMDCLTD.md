# GMDCLTD — Gujarat Mineral Development Corporation Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 24 sessions; pivot ₹507.00 is 17.1% above the last close ₹432.90.** Does not qualify — fails clear uptrend, prior uptrend, flat length, flat depth, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/GMDCLTD.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -11.9%, Nifty 500 +2.9%, Nifty Smallcap 250 +10.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 1997-12-17 (29.0 years ago).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.34x the average day of the 10 weeks before them — lighter — week by week 0.36x → 0.30x → 0.37x (mixed), while the price went -7.1%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,517,002 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 552,786 | 0.36x | -2.8% |
| 2026-12-11 | 5 | 454,573 | 0.30x | -3.5% |
| 2026-12-15 (in progress) | 2 | 555,804 | 0.37x | -0.9% |
| **The 3 weeks** | 12 | 512,367 | **0.34x** | **-7.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹432.90 | ₹771.90 | ₹394.55 | 43.9% | ₹451.60 | ₹534.67 | 1,403,396 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹507.00 | 2026-11-11 | ₹507.00 |
| low −17% | 2026-12-15 | ₹421.00 |
| Pivot | 2026-11-11 | ₹507.00 |
| Last close | 2026-12-15 | ₹432.90 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 34.3% under the year's high ₹771.90 (2026-04-17) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 28.5% from ₹394.55 (2026-11-02) to ₹507.00 (2026-11-11) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.2%; the stock's usual weekly range 8.6%); ranges 7.4%, 8.3%, 6.3%, 3.6%, 6.0%, 4.9% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 35.6% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 24 sessions (4.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.0% from the base's high ₹507.00 to its low ₹421.00 (2026-12-15) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.2% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 17.0% down from the top, 1.1 months from the start (2026-11-11) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.8 weeks, 2026-11-11 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 97 then 91 (first third = 100); -13.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 44.9% over 33 weeks (2026-04-30 → 2026-12-15) and has improved for 0 weeks since; still 44.9% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -28.7%, the Nifty 500 +5.7% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.3% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2025-12-26 | Breakout on 2026-04-16 over the pivot ₹643.00 on volume +1211.8% vs normal; last close ₹432.90, -32.7% from the pivot — since fallen below the base's last low (the same base also meets the flat base rules) | no | on top, three bottoms |
| Double bottom | 2026-02-09 | Breakout on 2026-04-07 over the pivot ₹585.75 on volume -11.3% vs normal; last close ₹432.90, -26.1% from the pivot | no | vs market, base length, breakout volume |
| Cup with handle | 2025-11-10 | Breakout on 2025-12-26 over the pivot ₹575.90 on volume +464.9% vs normal; last close ₹432.90, -24.8% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, upper half, above 10wk, handle drop, consolidation, rs recovery |
| Double bottom | 2025-10-10 | Breakout on 2025-12-26 over the pivot ₹575.90 on volume +464.9% vs normal; last close ₹432.90, -24.8% from the pivot | no | vs market, base length, second bottom, rs in base, rs recovery |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
