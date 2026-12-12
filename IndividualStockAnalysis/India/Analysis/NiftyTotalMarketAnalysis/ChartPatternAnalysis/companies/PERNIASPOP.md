# PERNIASPOP — PURPLE STYLE LABS LIMITED

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹552.25 is 2.8% above the last close ₹537.10.** Does not qualify — fails flat length, flat depth.

![weekly chart with the general market](../charts/PERNIASPOP.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 891). It ranks 891 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -5.5%, Nifty 500 +4.9%, Nifty Microcap 250 -5.0%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-09-07 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 1.03x the average day of the 10 weeks before them — about the same — week by week 0.32x → 1.18x → 2.07x (rising), while the price went +10.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (85,669 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 27,258 | 0.32x | -1.0% |
| 2026-12-04 | 5 | 101,227 | 1.18x | +0.1% |
| 2026-12-08 (in progress) | 2 | 177,109 | 2.07x | +11.0% |
| **The 3 weeks** | 11 | 88,126 | **1.03x** | **+10.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹537.10 | ₹588.90 | ₹453.80 | 8.8% | ₹504.71 | — | 71,932 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −18% | 2026-11-26 | ₹453.80 |
| base high ₹552.25 | 2026-12-02 | ₹552.25 |
| Pivot | 2026-12-02 | ₹552.25 |
| Last close | 2026-12-08 | ₹537.10 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 40 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 40 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 2 tight week(s) of the last 6 (range ≤ 5.5%; the stock's usual weekly range 9.1%); ranges 9.1%, 4.2%, 2.9%, 8.5%, 18.7%, 12.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 49.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-12-04); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 17.8% from the base's high ₹552.25 to its low ₹453.80 (2026-11-26) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.8% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.6% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-26) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — a square box (4–7 weeks, 13.6% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 96 then 101 (first third = 100); +4.4% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -3.4% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
