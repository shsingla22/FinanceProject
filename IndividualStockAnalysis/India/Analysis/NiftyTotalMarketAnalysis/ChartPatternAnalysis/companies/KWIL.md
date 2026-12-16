# KWIL — KWALITY WALL'S (INDIA) L

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-15 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹44.58 is 7.0% above the last close ₹41.66.** Does not qualify — fails clear uptrend, flat length, consolidation, rs recovery.

![weekly chart with the general market](../charts/KWIL.png)

**The market around it.** Not in the Nifty Total Market: it is one of the 1,250 largest listed companies by market value (rank 592). Its size segment is the Nifty Microcap 250. Over the last year: the stock +41.6%, Nifty 500 +3.1%, Nifty Microcap 250 +14.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2026-02-16 (0.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"). It made its 52-week low ₹22.24 on 2026-03-30, with the Nifty 500 in a correction, and is +87.3% off it, above a rising 10-week average: a newcomer bouncing back (§12).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.84x the average day of the 10 weeks before them — about the same — week by week 0.62x → 1.10x → 0.73x (mixed), while the price went +0.4%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (10,743,038 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-12-04 | 5 | 6,683,211 | 0.62x | -5.4% |
| 2026-12-11 | 5 | 11,831,236 | 1.10x | +6.8% |
| 2026-12-15 (in progress) | 2 | 7,801,034 | 0.73x | -0.6% |
| **The 3 weeks** | 12 | 9,014,525 | **0.84x** | **+0.4%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹41.66 | ₹50.68 | ₹22.24 | 17.8% | ₹39.95 | ₹37.97 | 10,517,735 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹44.58 | 2026-11-19 | ₹44.58 |
| low −14% | 2026-12-09 | ₹38.50 |
| Pivot | 2026-11-19 | ₹44.58 |
| Last close | 2026-12-15 | ₹41.66 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 12.0% under the year's high ₹50.68 (2026-08-24) — a lower high: the stock was not rising into the base; the 30-week average rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 100.4% from ₹22.24 (2026-03-30) to ₹44.58 (2026-11-19) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 6.1%; the stock's usual weekly range 10.2%); ranges 8.8%, 7.8%, 11.3%, 10.0%, 3.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-04) traded 75.5% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-19 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 13.6% from the base's high ₹44.58 to its low ₹38.50 (2026-12-09) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 13.6% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.0% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 13.6% down from the top, 0.7 months from the start (2026-11-19) to the low (2026-12-09) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-19 to 2026-12-15 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-04), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 95 then 97 (first third = 100); -4.8% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 21.6% over 9 weeks (2026-08-21 → 2026-10-23) and has improved for 8 weeks since; still 16.2% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-15: the stock +11.8%, the Nifty 500 +5.7% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line +1.9% over the base's last 6 weeks | ✅ pass |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Base on top of base | 2026-06-12 | Breakout on 2026-08-20 over the pivot ₹39.45 on volume +594.7% vs normal; last close ₹41.66, +5.6% from the pivot | no | market new lows |
| Flat base | 2026-05-07 | Breakout on 2026-06-04 over the pivot ₹31.19 on volume +839.3% vs normal; last close ₹41.66, +33.6% from the pivot | no | flat length, flat depth, consolidation |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
