# CAMS — Computer Age Management Services Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 15 sessions; pivot ₹772.00 is 6.6% above the last close ₹724.00.** Does not qualify — fails prior uptrend, flat length, consolidation, rs recovery, rs outperform.

![weekly chart with the general market](../charts/CAMS.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock -6.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2021-05-07 (5.6 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years"; 5–10 years in, the age at which young growth stocks tend to have their fastest earnings).

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 1.08x → 0.72x → 0.41x (falling), while the price went -0.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (1,678,327 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 1,810,506 | 1.08x | +2.1% |
| 2026-12-04 | 5 | 1,206,283 | 0.72x | -0.7% |
| 2026-12-08 (in progress) | 2 | 686,220 | 0.41x | -1.4% |
| **The 3 weeks** | 11 | 1,331,443 | **0.79x** | **-0.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹724.00 | ₹844.90 | ₹611.40 | 14.3% | ₹704.14 | ₹741.50 | 1,674,815 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹772.00 | 2026-11-17 | ₹772.00 |
| low −8% | 2026-11-19 | ₹706.50 |
| Pivot | 2026-11-17 | ₹772.00 |
| Last close | 2026-12-08 | ₹724.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 8.6% under the year's high ₹844.90 (2026-05-08); the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 26.3% from ₹611.40 (2026-03-23) to ₹772.00 (2026-11-17) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 4 (range ≤ 3.9%; the stock's usual weekly range 6.4%); ranges 9.0%, 6.8%, 5.1%, 2.2% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 21.2% of the base's average weekly volume | ✅ pass |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 15 sessions (3.0 weeks) from 2026-11-17 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 8.5% from the base's high ₹772.00 to its low ₹706.50 (2026-11-19) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 8.5% deep | ✅ pass |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves +0.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | -4.4% from the double bottom pivot ₹807.45 (breakout 2026-06-18) to the base's start | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 8.5% down from the top, 0.1 months from the start (2026-11-17) to the low (2026-11-19) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.0 weeks, 2026-11-17 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 2 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20, 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 100 then 98 (first third = 100); -0.9% from the base's start to its end | ✅ pass |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 17.6% over 31 weeks (2026-05-08 → 2026-12-08) and has improved for 0 weeks since; still 17.6% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -2.2%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -0.1% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Double bottom | 2026-05-08 | Breakout on 2026-06-18 over the pivot ₹807.45 on volume +35.8% vs normal; last close ₹724.00, -10.3% from the pivot | no | clear uptrend, vs market, base length, second bottom, breakout volume, rs in base |
| Double bottom | 2026-02-11 | Breakout on 2026-04-08 over the pivot ₹682.00 on volume -4.6% vs normal; last close ₹724.00, +6.2% from the pivot | no | clear uptrend, prior uptrend, base length, breakout volume, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
