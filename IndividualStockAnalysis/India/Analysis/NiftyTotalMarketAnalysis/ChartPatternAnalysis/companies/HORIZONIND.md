# HORIZONIND — HORIZON INDUSTRIAL PRKS L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 16 sessions; pivot ₹50.33 is 5.7% above the last close ₹47.61.** Does not qualify — fails flat length, consolidation, rs in base.

![weekly chart with the general market](../charts/HORIZONIND.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 467). Its size segment is the Nifty Smallcap 250. Over the last year: the stock -18.1%, Nifty 500 +3.0%, Nifty Smallcap 250 -1.6%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-24 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.80x the average day of the 10 weeks before them — about the same — week by week 0.81x → 0.83x → 0.77x (mixed), while the price went -2.6%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (4,008,052 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 3,264,787 | 0.81x | -1.2% |
| 2026-12-04 | 5 | 3,334,380 | 0.83x | +0.7% |
| 2026-12-11 | 5 | 3,070,593 | 0.77x | -2.1% |
| **The 3 weeks** | 14 | 3,220,287 | **0.80x** | **-2.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹47.61 | ₹60.25 | ₹41.44 | 21.0% | ₹46.81 | — | 3,875,690 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹50.33 | 2026-11-19 | ₹50.33 |
| low −7% | 2026-12-09 | ₹46.61 |
| Pivot | 2026-11-19 | ₹50.33 |
| Last close | 2026-12-11 | ₹47.61 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 60 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 60 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 4 (range ≤ 5.1%; the stock's usual weekly range 8.6%); ranges 9.9%, 4.9%, 4.3%, 5.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-11) traded 89.0% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 16 sessions (3.2 weeks) from 2026-11-19 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 7.4% from the base's high ₹50.33 to its low ₹46.61 (2026-12-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 7.4% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -3.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 7.4% down from the top, 0.7 months from the start (2026-11-19) to the low (2026-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.2 weeks, 2026-11-19 to 2026-12-11 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-11), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 97 (first third = 100); -3.2% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -1.4% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
