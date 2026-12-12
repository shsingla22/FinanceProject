# GRWRHITECH — Garware Hi-Tech Films Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 19 sessions; pivot ₹8,079.50 is 15.3% above the last close ₹7,010.00.** Does not qualify — fails flat length, flat depth, consolidation, rs in base.

![weekly chart with the general market](../charts/GRWRHITECH.png)

**The market around it.** Its size segment is the Nifty Smallcap 250. Over the last year: the stock +84.0%, Nifty 500 +2.0%, Nifty Smallcap 250 +8.8%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2022-02-03 (4.8 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.85x the average day of the 10 weeks before them — about the same — week by week 1.03x → 0.37x → 1.71x (mixed), while the price went -9.9%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (72,419 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 74,422 | 1.03x | -2.6% |
| 2026-12-04 | 5 | 26,646 | 0.37x | -1.0% |
| 2026-12-08 (in progress) | 2 | 123,768 | 1.71x | -6.6% |
| **The 3 weeks** | 11 | 61,678 | **0.85x** | **-9.9%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹7,010.00 | ₹8,079.50 | ₹2,690.70 | 13.2% | ₹7,327.50 | ₹6,927.34 | 71,959 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹8,079.50 | 2026-11-11 | ₹8,079.50 |
| low −15% | 2026-12-08 | ₹6,860.00 |
| Pivot | 2026-11-11 | ₹8,079.50 |
| Last close | 2026-12-08 | ₹7,010.00 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is the year's high; the 30-week average rising into the peak | ✅ pass |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 200.3% from ₹2,690.70 (2026-01-21) to ₹8,079.50 (2026-11-11) | ✅ pass |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 5.8%; the stock's usual weekly range 9.6%); ranges 7.7%, 9.8%, 8.8%, 5.4%, 10.0% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-12-08) traded 106.7% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 19 sessions (3.8 weeks) from 2026-11-11 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 15.1% from the base's high ₹8,079.50 to its low ₹6,860.00 (2026-12-08) | ❌ **fail** |
| Flat base | … 10% is the tighter of the two. | 15.1% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -7.4% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 15.1% down from the top, 0.9 months from the start (2026-11-11) to the low (2026-12-08) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.8 weeks, 2026-11-11 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-12-08), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 90 (first third = 100); -8.9% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line is 14.2% under its 52-week high (2026-11-08) — no RS decline left to offset | ✅ pass |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock +20.0%, the Nifty 500 +9.5% | ✅ pass |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -9.4% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Flat base | 2026-07-10 | Breakout on 2026-08-04 over the pivot ₹7,249.00 on volume +6.3% vs normal; last close ₹7,010.00, -3.3% from the pivot | no | flat length, breakout volume, consolidation |
| Double bottom | 2025-05-30 | Breakout on 2026-02-04 over the pivot ₹4,275.00 on volume +1270.4% vs normal; last close ₹7,010.00, +64.0% from the pivot | no | clear uptrend, vs market, base length, wide loose, rs recovery |
| Ascending base | 2025-08-21 | Breakout on 2026-02-02 over the pivot ₹3,168.00 on volume +221.8% vs normal; last close ₹7,010.00, +121.3% from the pivot | no | clear uptrend, three pullbacks, market pullbacks, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
