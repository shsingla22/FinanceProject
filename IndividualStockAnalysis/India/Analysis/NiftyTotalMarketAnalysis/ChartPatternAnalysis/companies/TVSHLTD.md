# TVSHLTD — TVS HOLDINGS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹13,800.00 is 14.9% above the last close ₹12,012.00.** Does not qualify — fails clear uptrend, prior uptrend, flat length, sideways, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/TVSHLTD.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 313). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -16.7%, Nifty 500 +2.9%, Nifty Smallcap 250 +11.9%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2012-10-23 (14.1 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.15x the average day of the 10 weeks before them — lighter — week by week 0.24x → 0.10x → 0.07x (falling), while the price went -9.9%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (23,834 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 5,825 | 0.24x | -5.3% |
| 2026-12-11 | 5 | 2,336 | 0.10x | -2.9% |
| 2026-12-15 (in progress) | 2 | 1,750 | 0.07x | -2.0% |
| **The 3 weeks** | 12 | 3,692 | **0.15x** | **-9.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹12,012.00 | ₹15,800.00 | ₹10,790.00 | 24.0% | ₹12,436.10 | ₹13,139.27 | 21,873 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹13,800.00 | 2026-11-19 | ₹13,800.00 |
| low −13% | 2026-12-15 | ₹12,000.00 |
| Pivot | 2026-11-19 | ₹13,800.00 |
| Last close | 2026-12-15 | ₹12,012.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 15.3% under the year's high ₹16,297.00 (2025-11-18) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 27.9% from ₹10,790.00 (2026-10-26) to ₹13,800.00 (2026-11-19) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 3.6%; the stock's usual weekly range 6.0%); ranges 13.0%, 4.3%, 8.0%, 4.4%, 2.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-15) traded 18.0% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-19 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.0% from the base's high ₹13,800.00 to its low ₹12,000.00 (2026-12-15) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -13.3% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.0% down from the top, 0.9 months from the start (2026-11-19) to the low (2026-12-15) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-19 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 92 then 89 (first third = 100); -11.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 25.7% over 37 weeks (2026-04-02 → 2026-12-15) and has improved for 0 weeks since; still 25.7% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock -9.8%, the Nifty 500 +7.1% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -11.2% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2026-01-08 | Breakout on 2026-02-11 over the pivot ₹15,700.00 on volume -3.2% vs normal; last close ₹12,012.00, -23.5% from the pivot — since fallen below the base's last low | no | vs market, rounded, base length, shakeout, no wedge, breakout volume, consolidation |
| Double bottom | 2025-11-18 | Breakout on 2026-02-11 over the pivot ₹15,700.00 on volume -3.2% vs normal; last close ₹12,012.00, -23.5% from the pivot — since fallen below the base's last low | no | vs market, shakeout, no wedge, breakout volume |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
