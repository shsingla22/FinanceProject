# SHARDACROP — Sharda Cropchem Ltd.

*Chart-pattern skill · daily prices from NSE, volume NSE + BSE, to 2026-12-08 · adjusted for splits and bonuses*

**Flat base: Flat base forming for 18 sessions; pivot ₹750.00 is 11.2% above the last close ₹674.55.** Does not qualify — fails clear uptrend, prior uptrend, flat length, consolidation, rs in base, rs recovery, rs outperform.

![weekly chart with the general market](../charts/SHARDACROP.png)

**The market around it.** Its size segment is the Nifty Microcap 250. Over the last year: the stock -22.3%, Nifty 500 +2.0%, Nifty Microcap 250 +10.1%. The Nifty 500 is in uptrend today.

**Listed on NSE** on 2014-09-23 (12.2 years ago) — a newer stock, a new issue of the last 15 years (§12: "track all the new issues that have emerged in the last 10-15 years").

## Volume — the last 3 weeks against the weeks before

The last 3 weeks traded 0.79x the average day of the 10 weeks before them — about the same — week by week 1.01x → 0.54x → 0.95x (mixed), while the price went +2.1%: **volume about the same as before**.

Each week's average volume a day (NSE + BSE) against the average day of the 10 weeks before the three (135,122 shares):

| Week ending | Sessions | Average volume a day | Against the earlier weeks | Price change in the week |
|---|---:|---:|---:|---:|
| 2026-11-27 | 4 | 135,944 | 1.01x | +3.4% |
| 2026-12-04 | 5 | 73,353 | 0.54x | -0.6% |
| 2026-12-08 (in progress) | 2 | 128,634 | 0.95x | -0.7% |
| **The 3 weeks** | 11 | 106,164 | **0.79x** | **+2.1%** |

## Where the stock stands

| Last close | 52-week high | 52-week low | Below the high | 10-week average | 30-week average | Average daily volume (50 days, NSE + BSE) |
|---:|---:|---:|---:|---:|---:|---:|
| ₹674.55 | ₹1,297.00 | ₹622.50 | 48.0% | ₹687.35 | ₹785.44 | 131,394 |

## The pattern: Flat base

| Point | Date | Price |
|---|---|---:|
| base high ₹750.00 | 2026-11-12 | ₹750.00 |
| low −15% | 2026-11-23 | ₹638.00 |
| Pivot | 2026-11-12 | ₹750.00 |
| Last close | 2026-12-08 | ₹674.55 |

## The rules, one by one

Core rules must all pass for the pattern to qualify; the others strengthen it. Where the document gives no number, the skill's reading of it is in `config.py` and in `HOW_THE_SKILL_WORKS.md`.

| | Rule (from the document) | Measured | Result |
|---|---|---|---|
| General · core | There should be a clear and definite price uptrend before the base begins. | the left peak is 42.2% under the year's high ₹1,297.00 (2026-02-13) — a lower high: the stock was not rising into the base; the 30-week average NOT rising into the peak | ❌ **fail** |
| General · core | Look for at least a 30% increase in the prior uptrend. | up 20.5% from ₹622.50 (2026-10-26) to ₹750.00 (2026-11-12) | ❌ **fail** |
| General | Constructive patterns have tight price areas — small variation from high to low of a week. | 1 tight week(s) of the last 5 (range ≤ 4.8%; the stock's usual weekly range 8.0%); ranges 9.9%, 11.8%, 7.4%, 2.8%, 5.9% | ❌ **fail** |
| General | Look for volume dry-ups near the lows of a price pattern. | the quietest week near the low (2026-11-27) traded 101.6% of the base's average weekly volume | ❌ **fail** |
| General | Big volume increases are valuable: on the buy side they signal accumulation — high volume with price advancing (weekly volume). | 0 up week(s) on volume ≥ 1.5x the 10-week average; 0 such down week(s) | ❌ **fail** |
| Flat base · core | It moves sideways for at least 5 or 6 weeks. | 18 sessions (3.6 weeks) from 2026-11-12 | ❌ **fail** |
| Flat base · core | It does not correct more than 10% or 15%. | 14.9% from the base's high ₹750.00 to its low ₹638.00 (2026-11-23) | ✅ pass |
| Flat base | … 10% is the tighter of the two. | 14.9% deep | ❌ **fail** |
| Flat base · core | It moves straight sideways in a tight price range. | the closes' trend line moves -6.3% across the base | ✅ pass |
| Flat base | Usually a second-stage base, after a 20%+ advance off a cup with handle, saucer with handle or double bottom. | no breakout from a cup, saucer or double bottom in the six months before | ❌ **fail** |
| Pivot and breakout · core | The pivot point is the breakout on high volume (at least 40–50% above normal, the cup's measure). | no breakout yet | — n/a |
| Wide and loose (§9) · core | Declining too much and taking too much time is a wide and loose pattern (e.g. 40% from the top and 6 months to the second bottom) — failure prone. | 14.9% down from the top, 0.4 months from the start (2026-11-12) to the low (2026-11-23) | ✅ pass |
| Faulty structure (§10) · core | The most reliable patterns have 7–8 weeks of price consolidation (flat bases 5–6 weeks, a square box 4–7 weeks; high tight flags excepted). | 3.6 weeks, 2026-11-12 to 2026-12-08 — too short | ❌ **fail** |
| Faulty structure (§10) · core | Heavy selling volume in the base is a red flag. | 0 down week(s) on 2x+ the 10-week average volume; 0 up week(s) on such volume | ✅ pass |
| Faulty structure (§10) · core | Three bottoms is a red flag, not a good pattern. | 1 bottom(s) in the lowest quarter of the base (weeks to 2026-11-20), each after a weekly close back above its midpoint and 3+ weeks after the one before | ✅ pass |
| Faulty structure (§10) | A head and shoulders is a weaker pattern. | no head-and-shoulders bottom in the base | ✅ pass |
| Relative strength (§9, §11) · core | A declining trend of the relative strength line throughout the pattern is a clue to a faulty, loose pattern. | the RS line (vs the Nifty 500) over the base's thirds: 98 then 95 (first third = 100); -9.8% from the base's start to its end — falling throughout | ❌ **fail** |
| Relative strength (§9, §11) · core | The RS improvement period should be proportional to the RS decline it offsets (3 months of improvement does not offset a 7-month decline). | the RS line fell 49.1% over 40 weeks (2026-02-13 → 2026-11-20) and has improved for 3 weeks since; still 48.4% under its high | ❌ **fail** |
| Relative strength (§9, §11) · core | Buy stocks performing better than the general market just as they begin to emerge from sound bases. | six months to 2026-12-08: the stock -22.3%, the Nifty 500 +9.5% | ❌ **fail** |
| Relative strength (§9, §11) | Tight bases, with less volume at the base and improving relative price strength, should be looked for. | the RS line -8.6% over the base's last 6 weeks | ❌ **fail** |

## Other patterns found in the year

| Pattern | Started | Stage | Qualifies | Fails |
|---|---|---|---|---|
| Cup with handle | 2025-10-30 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹674.55, -29.0% from the pivot — since fallen below the base's last low | no | clear uptrend, vs market, upper half, above 10wk, handle drop, rs recovery, rs outperform |
| Double bottom | 2025-10-30 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹674.55, -29.0% from the pivot (2 other bases of the same kind, from 2025-12-16, 2025-09-02, broke out the same day) | no | clear uptrend, vs market, second bottom, rs recovery, rs outperform |
| Flat base | 2025-12-16 | Breakout on 2026-01-29 over the pivot ₹949.70 on volume +1794.2% vs normal; last close ₹674.55, -29.0% from the pivot — since fallen below the base's last low | no | clear uptrend, flat depth, sideways, rs recovery, rs outperform |

*Source: the exchanges' daily bhavcopy files (NSE prices; NSE and BSE volume) and NSE's index files, stored in `PriceVolume/NiftyTotalMarket/`.*
