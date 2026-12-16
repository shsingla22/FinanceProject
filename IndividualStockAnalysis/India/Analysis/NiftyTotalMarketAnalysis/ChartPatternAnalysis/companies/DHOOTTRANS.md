# DHOOTTRANS — DHOOT TRANSMISSION LTD

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 28 sessions; pivot ₹1,840.00 is 2.8% above the last close ₹1,790.40.** Does not qualify — fails flat depth, sideways.

![weekly chart with the general market](../charts/DHOOTTRANS.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 271). Its size segment is the Nifty Smallcap 250. Over the last year: the stock +50.8%, Nifty 500 +2.7%, Nifty Smallcap 250 -1.5%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-08-17 (0.3 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.65x the average day of the 10 weeks before them — lighter — week by week 0.39x → 0.91x → 0.63x (mixed), while the price went +10.7%: **rising on lighter volume**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (887,858 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 349,726 | 0.39x | +1.6% |
| 2026-12-11 | 5 | 805,096 | 0.91x | +8.6% |
| 2026-12-15 (in progress) | 2 | 555,522 | 0.63x | +0.3% |
| **The 3 weeks** | 12 | 573,763 | **0.65x** | **+10.7%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹1,790.40 | ₹1,840.00 | ₹1,131.00 | 2.7% | ₹1,613.15 | — | 737,952 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| low −18% | 2026-11-25 | ₹1,516.00 |
| base high ₹1,840.00 | 2026-12-15 | ₹1,840.00 |
| Pivot | 2026-12-15 | ₹1,840.00 |
| Last close | 2026-12-15 | ₹1,790.40 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | only 55 sessions of history before the left peak | — n/a |
| General · core | Look for at least a 30% increase in the prior uptrend. | only 55 sessions of history before the left peak | — n/a |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 4 tight week(s) of the last 6 (range ≤ 8.8%; the stock's usual weekly range 14.7%); ranges 10.1%, 7.5%, 6.7%, 6.1%, 12.4%, 4.4% | ✅ pass |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 69.3% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 28 sessions (5.6 weeks) from 2026-11-05 | ✅ pass |
| Flat base · core | It does not correct more than 10% or 15%. | 17.6% from the base's high ₹1,840.00 to its low ₹1,516.00 (2026-11-25) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 17.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +11.1% across the base | ❌ **fail** |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 11.3% down from the top, 0.7 months from the start (2026-11-05) to the low (2026-11-25) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 5.6 weeks, 2026-11-05 to 2026-12-15 — a flat base of 5+ weeks | ✅ pass |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-08, 2026-11-27), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 109 (first third = 100); +8.0% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | under six months of RS history | — n/a |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | under six months of history | — n/a |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +8.0% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-11-05 | Breakout on 2026-12-10 over the pivot ₹1,706.50 on volume -30.7% vs normal; last close ₹1,790.40, +4.9% from the pivot | no | depth, vs market, base length, breakout volume |
| Double bottom | 2026-09-15 | Breakout on 2026-12-08 over the pivot ₹1,685.00 on volume -36.8% vs normal; last close ₹1,790.40, +6.3% from the pivot | no | vs market, breakout volume, rs in base |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
