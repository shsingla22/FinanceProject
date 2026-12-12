# GAJA — GAJA ALT ASSET MGT LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 23 sessions; pivot ₹144.21 is 14.9% above the last close ₹125.47.** Does not qualify — fails flat length, flat depth, sideways, consolidation, rs in base.

![weekly chart with the general market](../charts/GAJA.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 1,176). It ranks 1,176 by market value, beyond the Microcap 250 (ranks 501–750); the Nifty Microcap 250, the nearest index, stands in for its segment. Over the last year: the stock -25.6%, Nifty 500 +3.1%, Nifty Microcap 250 -4.5%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-26 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 2.02x the average day of the 10 weeks before them — heavier — week by week 4.99x → 0.33x → 0.31x (falling), while the price went -1.4%: **heavier volume with the price flat**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (893,679 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 4,458,672 | 4.99x | +2.9% |
| 2026-12-04 | 5 | 296,838 | 0.33x | -3.8% |
| 2026-12-08 (in progress) | 2 | 272,641 | 0.31x | -0.5% |
| **The 3 weeks** | 11 | 1,805,833 | **2.02x** | **-1.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹125.47 | ₹191.65 | ₹113.56 | 34.5% | ₹130.37 | — | 703,784 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹144.21 | 2026-11-05 | ₹144.21 |
| low −18% | 2026-11-20 | ₹118.26 |
| Pivot | 2026-11-05 | ₹144.21 |
| Last close | 2026-12-08 | ₹125.47 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 48 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 48 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 6 (range ≤ 6.4%; the stock's usual weekly range 10.7%); ranges 16.3%, 6.9%, 13.0%, 13.4%, 7.9%, 5.8% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 12.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 1 up week(s) on volume ≥ 1.5x the 10-week average (2026-11-27); 0 such down week(s) | ✅ pass |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 23 sessions (4.6 weeks) from 2026-11-05 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 18.0% from the base's high ₹144.21 to its low ₹118.26 (2026-11-20) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 18.0% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -11.0% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 18.0% down from the top, 0.5 months from the start (2026-11-05) to the low (2026-11-20) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.6 weeks, 2026-11-05 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 1 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 92 (first third = 100); -10.1% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.1% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
