# AWL — AWL Agri Business Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 40 sessions; pivot ₹198.50 is 22.5% above the last close ₹162.10.** Does not qualify — fails clear uptrend, prior uptrend, flat depth, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/AWL.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -35.9%, Nifty 500 +1.6%, Nifty Smallcap 250 +9.7%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-02-08 (4.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.58x the average day of the 10 weeks before them — lighter — week by week 0.73x → 0.58x → 0.47x (falling), while the price went -5.7%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (2,440,862 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,779,975 | 0.73x | -1.6% |
| 2026-12-04 | 5 | 1,411,840 | 0.58x | -2.2% |
| 2026-12-11 | 5 | 1,150,988 | 0.47x | -2.0% |
| **The 3 weeks** | 14 | 1,423,860 | **0.58x** | **-5.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹162.10 | ₹254.00 | ₹159.65 | 36.2% | ₹170.81 | ₹182.73 | 2,123,777 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹198.50 | 2026-10-15 | ₹198.50 |
| low −20% | 2026-10-28 | ₹159.65 |
| Pivot | 2026-10-15 | ₹198.50 |
| Last close | 2026-12-11 | ₹162.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 29.8% under the year's high ₹282.90 (2025-11-21) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 16.0% from ₹171.19 (2026-03-16) to ₹198.50 (2026-10-15) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 3.5%; the stock's usual weekly range 5.9%); ranges 4.3%, 3.6%, 6.4%, 5.1%, 5.2%, 3.4% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 56.9% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 40 sessions (8.0 weeks) from 2026-10-15 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 19.6% from the base's high ₹198.50 to its low ₹159.65 (2026-10-28) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 19.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -8.1% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -0.2% from the double bottom pivot ₹198.95 (breakout 2026-08-26) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 19.6% down from the top, 0.4 months from the start (2026-10-15) to the low (2026-10-28) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 8.0 weeks, 2026-10-15 to 2026-12-11 | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-10-30), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 88 then 86 (first third = 100); -20.4% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 35.3% over 51 weeks (2025-12-19 → 2026-12-11) and has improved for 0 weeks since; still 35.3% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-11: the stock -12.6%, the Nifty 500 +9.6% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -10.8% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-08-25 | Breakout on 2026-10-15 over the pivot ₹189.33 on volume +58.6% vs normal; last close ₹162.10, -14.4% from the pivot | no | clear uptrend, prior uptrend, base length, second bottom, rs recovery |
| Double bottom | 2026-05-07 | Breakout on 2026-08-26 over the pivot ₹198.95 on volume -2.8% vs normal; last close ₹162.10, -18.5% from the pivot | no | clear uptrend, prior uptrend, vs market, breakout volume, rs recovery, rs outperform |
| Flat base | 2026-03-11 | Breakout on 2026-04-22 over the pivot ₹198.81 on volume +202.7% vs normal; last close ₹162.10, -18.5% from the pivot — since fallen below the base's last low | no | clear uptrend, prior uptrend, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
