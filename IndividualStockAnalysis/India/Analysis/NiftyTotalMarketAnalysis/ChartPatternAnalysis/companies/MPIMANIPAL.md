# MPIMANIPAL — MANIPAL PAYMENT & IDE S L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-11 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 20 sessions; pivot ₹340.40 is 12.9% above the last close ₹301.55.** Does not qualify — fails flat length, rs in base.

![weekly chart with the general market](../charts/MPIMANIPAL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 639). Its size segment is the Nifty Microcap 250. Over the last year: the stock -12.6%, Nifty 500 +6.9%, Nifty Microcap 250 -3.2%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-09-17 (0.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.17x the average day of the 10 weeks before them — lighter — week by week 0.10x → 0.06x → 0.34x (mixed), while the price went -6.6%: **selling drying up — lighter volume as the price falls**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,529,695 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 152,861 | 0.10x | -5.2% |
| 2026-12-04 | 5 | 92,420 | 0.06x | -0.8% |
| 2026-12-11 | 5 | 522,005 | 0.34x | -0.7% |
| **The 3 weeks** | 14 | 263,112 | **0.17x** | **-6.6%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹301.55 | ₹458.00 | ₹294.70 | 34.2% | ₹317.30 | — | 596,115 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹340.40 | 2026-11-13 | ₹340.40 |
| low −13% | 2026-12-11 | ₹297.00 |
| Pivot | 2026-11-13 | ₹340.40 |
| Last close | 2026-12-11 | ₹301.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 39 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 39 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 3 tight week(s) of the last 5 (range ≤ 7.5%; the stock's usual weekly range 12.5%); ranges 9.4%, 6.8%, 6.7%, 4.5%, 11.0% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 33.7% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 20 sessions (4.0 weeks) from 2026-11-13 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 12.7% from the base's high ₹340.40 to its low ₹297.00 (2026-12-11) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 12.7% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -5.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 12.7% down from the top, 0.9 months from the start (2026-11-13) to the low (2026-12-11) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 4.0 weeks, 2026-11-13 to 2026-12-11 — a square box (4–7 weeks, 12.7% deep) | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 94 then 92 (first third = 100); -8.3% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.9% over the base's last 6 weeks | ❌ **fail** |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
